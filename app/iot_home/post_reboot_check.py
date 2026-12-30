"""Record local post-reboot and watchdog health checks."""

from __future__ import annotations

import argparse
import json
import re
import sqlite3
import subprocess
import time
import urllib.error
import urllib.request
import zlib
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from typing import NamedTuple

from .db import (
    DEFAULT_DB_PATH,
    connect,
    init_db,
    record_monitoring_event,
)
from .db_maintenance import check_compressed_backup

DEFAULT_BACKUP_DIR = Path("data/backups")
WATCHDOG_RELAY_RE = re.compile(
    r"^(?P<prefix>.*?)(?P<stamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}),\d{3} "
    r"(?P<level>\w+) (?P<message>Activating GPIO\d+ to remove target power|"
    r"Target power restored after \d+s)"
)


class CheckResult(NamedTuple):
    name: str
    ok: bool
    message: str
    details: dict


def parse_timestamp(value: str | None) -> datetime | None:
    if not value:
        return None
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def format_timestamp(value: datetime | None) -> str | None:
    if value is None:
        return None
    return value.astimezone(UTC).isoformat().replace("+00:00", "Z")


def format_duration(seconds: int) -> str:
    remaining = max(0, int(seconds))
    days, remaining = divmod(remaining, 86400)
    hours, remaining = divmod(remaining, 3600)
    minutes, _ = divmod(remaining, 60)
    parts = []
    if days:
        parts.append(f"{days}d")
    if hours or days:
        parts.append(f"{hours}h")
    parts.append(f"{minutes}m")
    return " ".join(parts)


def current_boot_time() -> datetime | None:
    try:
        for line in Path("/proc/stat").read_text(encoding="utf-8").splitlines():
            if line.startswith("btime "):
                return datetime.fromtimestamp(int(line.split()[1]), tz=UTC)
    except (OSError, ValueError, IndexError):
        return None
    return None


def run_command(command: list[str], timeout: int = 20) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        check=False,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=timeout,
    )


def unit_state(unit: str) -> dict[str, str]:
    try:
        result = run_command(
            [
                "systemctl",
                "show",
                unit,
                "--property=ActiveState,UnitFileState,Result,ExecMainExitTimestampMonotonic",
            ]
        )
    except (OSError, subprocess.TimeoutExpired):
        return {}
    if result.returncode:
        return {}
    return dict(line.split("=", 1) for line in result.stdout.splitlines() if "=" in line)


def ready(state: dict[str, str]) -> bool:
    return state.get("ActiveState") == "active" and state.get("UnitFileState") == "enabled"


def check_services(services: tuple[str, ...]) -> CheckResult:
    states = {unit: unit_state(unit) for unit in services}
    failed = [unit for unit, state in states.items() if not ready(state)]
    message = "check " + ", ".join(failed) if failed else "core services active and enabled"
    return CheckResult("services", bool(states) and not failed, message, {"units": states})


def check_dashboard(url: str) -> CheckResult:
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            rows = json.load(response)
    except (OSError, urllib.error.URLError, json.JSONDecodeError) as exc:
        return CheckResult("dashboard_api", False, f"dashboard API failed: {exc}", {"url": url})
    if not isinstance(rows, list) or not rows or not all(isinstance(row, dict) for row in rows):
        return CheckResult(
            "dashboard_api", False, "dashboard API returned no usable records", {"url": url}
        )
    stale = [row.get("location") or row.get("deviceId") for row in rows if row.get("stale")]
    offline = [row.get("location") or row.get("deviceId") for row in rows if not row.get("online")]
    return CheckResult(
        "dashboard_api",
        True,
        f"dashboard API returned {len(rows)} device records",
        {"url": url, "total": len(rows), "stale": stale, "offline": offline},
    )


def check_database(db_path: Path) -> CheckResult:
    try:
        with closing(sqlite3.connect(db_path)) as conn:
            user_version = int(conn.execute("PRAGMA user_version").fetchone()[0])
            integrity = str(conn.execute("PRAGMA integrity_check").fetchone()[0])
    except sqlite3.Error as exc:
        return CheckResult("database", False, f"database check failed: {exc}", {"db": str(db_path)})
    return CheckResult(
        "database",
        integrity == "ok",
        f"database integrity {integrity}",
        {"db": str(db_path), "user_version": user_version, "integrity": integrity},
    )


def check_latest_backup(backup_dir: Path) -> CheckResult:
    try:
        latest = max(
            backup_dir.glob("iot-*.sqlite.gz"), key=lambda p: p.stat().st_mtime, default=None
        )
        if latest is None:
            return CheckResult("latest_backup", False, "no local SQLite archive", {})
        age = (time.time() - latest.stat().st_mtime) / 3600
        check_compressed_backup(latest)
    except (OSError, EOFError, RuntimeError, sqlite3.Error, zlib.error) as exc:
        return CheckResult("latest_backup", False, f"local restore failed: {exc}", {})
    current = 0 <= age <= 30
    message = (
        "local SQLite restore verified" if current else "local backup timestamp outside 30h window"
    )
    return CheckResult(
        "latest_backup", current, message, {"backup": str(latest), "age_hours": round(age, 2)}
    )


def check_db_maintenance() -> CheckResult:
    timer = unit_state("iot-home-db-maintenance.timer")
    job = unit_state("iot-home-db-maintenance.service")
    result = job.get("Result")
    exit_time = job.get("ExecMainExitTimestampMonotonic", "")
    ran = exit_time.isdigit() and int(exit_time) > 0
    if not ready(timer):
        message = "maintenance timer inactive or disabled"
    elif result != "success" or job.get("ActiveState") == "failed":
        message = "maintenance failed or result unavailable"
    elif not ran:
        message = "maintenance not yet verified since boot"
    else:
        message = "maintenance scheduled and last job succeeded"
    ok = ready(timer) and ran and result == "success" and job.get("ActiveState") != "failed"
    return CheckResult("db_maintenance", ok, message, {"timer": timer, "job": job})


def overall_status(results: list[CheckResult]) -> str:
    return "ok" if all(result.ok for result in results) else "warn"


def record_post_reboot_check(
    db_path: Path,
    *,
    backup_dir: Path,
    dashboard_url: str,
    services: tuple[str, ...],
) -> int:
    results = [
        check_services(services),
        check_dashboard(dashboard_url),
        check_database(db_path),
        check_latest_backup(backup_dir),
        check_db_maintenance(),
    ]
    status = overall_status(results)
    boot_time = current_boot_time()
    with closing(connect(db_path)) as conn:
        init_db(conn)
        return record_monitoring_event(
            conn,
            source="hub",
            event_type="post_reboot_check",
            severity="info" if status == "ok" else "warning",
            status=status,
            message="post-reboot verification passed"
            if status == "ok"
            else "post-reboot verification has warnings",
            details={
                "checks": [result._asdict() for result in results],
                "targetBootTime": format_timestamp(boot_time),
                "targetBootSource": "/proc/stat btime" if boot_time else None,
            },
        )


def parse_watchdog_relay_events(text: str) -> list[dict]:
    events = []
    for line in text.splitlines():
        match = WATCHDOG_RELAY_RE.match(line)
        if not match:
            continue
        events.append(
            {
                "created_at": match.group("stamp"),
                "level": match.group("level").lower(),
                "message": match.group("message"),
                "raw": line,
            }
        )
    return events


def latest_target_boot_before(conn: sqlite3.Connection, timestamp: str) -> dict | None:
    row = conn.execute(
        """
        SELECT created_at, details_json
        FROM monitoring_events
        WHERE event_type = 'post_reboot_check'
          AND created_at <= ?
        ORDER BY created_at DESC, id DESC
        LIMIT 1
        """,
        (timestamp,),
    ).fetchone()
    if row is None:
        return None

    details = {}
    if row["details_json"]:
        try:
            details = json.loads(row["details_json"])
        except json.JSONDecodeError:
            details = {}
    boot_time = parse_timestamp(details.get("targetBootTime")) or parse_timestamp(row["created_at"])
    if boot_time is None:
        return None
    return {
        "boot_time": boot_time,
        "boot_source": details.get("targetBootSource") or "post_reboot_check created_at",
    }


def annotate_watchdog_event(conn: sqlite3.Connection, event: dict) -> dict:
    details = {"journal": event["raw"]}
    if event["message"].startswith("Activating GPIO"):
        boot = latest_target_boot_before(conn, event["created_at"])
        event_time = parse_timestamp(event["created_at"])
        if boot and event_time:
            uptime_seconds = max(0, int((event_time - boot["boot_time"]).total_seconds()))
            details.update(
                {
                    "targetUptimeSeconds": uptime_seconds,
                    "targetUptime": format_duration(uptime_seconds),
                    "targetBootTime": format_timestamp(boot["boot_time"]),
                    "targetBootSource": boot["boot_source"],
                }
            )
    return details


def import_watchdog_events(db_path: Path, *, ssh_target: str, since: str) -> int:
    command = [
        "ssh",
        ssh_target,
        f"journalctl -u pi-watchdog.service --since {since!r} --no-pager",
    ]
    result = run_command(command, timeout=30)
    if result.returncode != 0:
        with closing(connect(db_path)) as conn:
            init_db(conn)
            record_monitoring_event(
                conn,
                source=ssh_target,
                event_type="watchdog_journal_import",
                severity="warning",
                status="warn",
                message="watchdog journal import failed",
                details={"returncode": result.returncode, "stderr": result.stderr.strip()},
            )
        return 0

    count = 0
    with closing(connect(db_path)) as conn:
        init_db(conn)
        for event in parse_watchdog_relay_events(result.stdout):
            record_monitoring_event(
                conn,
                source=ssh_target,
                event_type="watchdog_relay",
                severity="critical",
                status="recovery",
                message=event["message"],
                details=annotate_watchdog_event(conn, event),
                created_at=event["created_at"],
            )
            count += 1
    return count


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument("--backup-dir", type=Path, default=DEFAULT_BACKUP_DIR)
    parser.add_argument("--dashboard-url", default="http://127.0.0.1:8000/api/latest")
    parser.add_argument(
        "--service",
        action="append",
        default=[],
        help="Service to verify; defaults to the three core IoT services.",
    )
    parser.add_argument("--import-watchdog", action="store_true")
    parser.add_argument("--watchdog-ssh-target", default="pi-watchdog")
    parser.add_argument("--watchdog-since", default="24 hours ago")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    services = tuple(
        args.service
        or [
            "mosquitto.service",
            "iot-home-collector.service",
            "iot-home-dashboard.service",
        ]
    )
    event_id = record_post_reboot_check(
        args.db,
        backup_dir=args.backup_dir,
        dashboard_url=args.dashboard_url,
        services=services,
    )
    imported = 0
    if args.import_watchdog:
        imported = import_watchdog_events(
            args.db,
            ssh_target=args.watchdog_ssh_target,
            since=args.watchdog_since,
        )
    print(f"post_reboot_check_event={event_id} watchdog_events_imported={imported}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
