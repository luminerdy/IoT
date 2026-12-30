#!/usr/bin/env python3
"""External health monitor for the IoT Pi with guarded relay recovery."""

from __future__ import annotations

import http.client
import json
import logging
import math
import os
import socket
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import NamedTuple

LOG = logging.getLogger("pi-watchdog")


def env_bool(name: str, default: bool = False) -> bool:
    return os.getenv(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


TARGET_HOST = os.getenv("WATCHDOG_TARGET_HOST", "iot-pi.local")
GATEWAY_HOST = os.getenv("WATCHDOG_GATEWAY_HOST", "router.local")
DASHBOARD_URL = os.getenv("WATCHDOG_DASHBOARD_URL", f"http://{TARGET_HOST}:8000/api/latest")
CHECK_INTERVAL_SECONDS = max(15, int(os.getenv("WATCHDOG_CHECK_INTERVAL_SECONDS", "60")))
READING_MAX_AGE_SECONDS = max(60, int(os.getenv("WATCHDOG_READING_MAX_AGE_SECONDS", "1200")))
FAILURES_BEFORE_RECOVERY = max(2, int(os.getenv("WATCHDOG_FAILURES_BEFORE_RECOVERY", "10")))
RECOVERY_COOLDOWN_SECONDS = max(600, int(os.getenv("WATCHDOG_RECOVERY_COOLDOWN_SECONDS", "3600")))
RELAY_ENABLED = env_bool("WATCHDOG_RELAY_ENABLED")
RELAY_GPIO = int(os.getenv("WATCHDOG_RELAY_GPIO", "17"))
RELAY_OFF_SECONDS = max(5, int(os.getenv("WATCHDOG_RELAY_OFF_SECONDS", "15")))
STATE = Path(os.getenv("STATE_DIRECTORY", "/var/lib/pi-watchdog"))


def ping(host: str) -> bool:
    result = subprocess.run(
        ["ping", "-c", "1", "-W", "2", host],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    return result.returncode == 0


def tcp_open(host: str, port: int) -> bool:
    try:
        with socket.create_connection((host, port), timeout=3):
            return True
    except OSError:
        return False


class Dashboard(NamedTuple):
    reachable: bool
    fresh: bool
    detail: str


def dashboard_health() -> Dashboard:
    try:
        response = urllib.request.urlopen(DASHBOARD_URL, timeout=5)
    except urllib.error.HTTPError as exc:
        exc.close()
        return Dashboard(True, False, f"dashboard HTTP {exc.code}")
    except (OSError, http.client.HTTPException) as exc:
        return Dashboard(False, False, f"dashboard request failed: {exc}")
    try:
        with response:
            rows = json.load(response)
    except (OSError, ValueError, RecursionError, http.client.HTTPException):
        return Dashboard(True, False, "invalid or interrupted response")
    if not isinstance(rows, list) or not rows:
        return Dashboard(True, False, "dashboard returned no devices")
    ages = []
    for row in rows:
        if isinstance(row, dict):
            age = row.get("telemetryAgeSeconds", row.get("ageSeconds"))
            if type(age) is int and age >= 0:
                ages.append(age)
    count = sum(age <= READING_MAX_AGE_SECONDS for age in ages)
    return Dashboard(True, 2 * count >= len(rows), f"{count}/{len(rows)} devices fresh")


def outage_count(
    previous: int, gateway: bool, ping_ok: bool, ssh: bool, http_ok: bool, inhibited: bool
) -> int:
    if inhibited or not gateway or ping_ok or ssh or http_ok:
        return 0
    return previous + 1


def inhibited() -> bool:
    try:
        host = urllib.parse.urlsplit(DASHBOARD_URL).hostname
        if not host or host != TARGET_HOST.lower() or TARGET_HOST == GATEWAY_HOST:
            return True
        if RELAY_ENABLED and not os.getenv("WATCHDOG_TARGET_HOST"):
            return True
        (STATE / "maintenance").stat()
        return True
    except FileNotFoundError:
        return False
    except (OSError, ValueError):
        return True


def reserve_cycle(now: float) -> bool:
    """Persist the reservation before touching GPIO, even if the service dies mid-cycle."""
    stamp = STATE / "last-cycle"
    try:
        try:
            last = float(stamp.read_text(encoding="ascii"))
            if not math.isfinite(last) or last <= 0:
                raise ValueError("invalid recovery timestamp")
            if not recovery_cooldown_elapsed(last, now):
                return False
        except FileNotFoundError:
            pass
        pending = stamp.with_suffix(".tmp")
        with pending.open("w", encoding="ascii") as handle:
            handle.write(str(now))
            handle.flush()
            os.fsync(handle.fileno())
        pending.replace(stamp)
        return True
    except (ValueError, OSError):
        LOG.exception("Cannot verify or record cooldown; recovery inhibited")
        return False


def set_relay(active: bool) -> None:
    level = "dh" if active else "dl"
    pull = "pd" if not active else "pn"
    subprocess.run(
        ["pinctrl", "set", str(RELAY_GPIO), "op", level, pull],
        check=True,
    )


def power_cycle() -> None:
    LOG.critical("Activating GPIO%d to remove target power", RELAY_GPIO)
    set_relay(True)
    try:
        time.sleep(RELAY_OFF_SECONDS)
    finally:
        set_relay(False)
    LOG.critical("Target power restored after %ds", RELAY_OFF_SECONDS)


def recovery_cooldown_elapsed(last_recovery: float | None, now: float) -> bool:
    """Allow the first recovery immediately, then enforce the cooldown."""
    return last_recovery is None or now - last_recovery >= RECOVERY_COOLDOWN_SECONDS


def check_once(failures: int) -> int:
    gateway_ok = ping(GATEWAY_HOST)
    target_ping = ping(TARGET_HOST)
    ssh_ok = tcp_open(TARGET_HOST, 22)
    dashboard = dashboard_health()
    blocked = inhibited()
    count = outage_count(failures, gateway_ok, target_ping, ssh_ok, dashboard.reachable, blocked)
    if failures and not count and gateway_ok and (target_ping or ssh_ok or dashboard.reachable):
        LOG.info("Target recovered after %d failed checks", failures)
    if gateway_ok and target_ping and ssh_ok and dashboard.fresh and not blocked:
        LOG.info("Healthy: %s", dashboard.detail)
    else:
        LOG.warning(
            "Failed check %d/%d: gateway=%s ping=%s ssh=%s http=%s inhibited=%s (%s)",
            count,
            FAILURES_BEFORE_RECOVERY,
            gateway_ok,
            target_ping,
            ssh_ok,
            dashboard.reachable,
            blocked,
            dashboard.detail,
        )
    if count >= FAILURES_BEFORE_RECOVERY:
        if not RELAY_ENABLED:
            LOG.warning("Recovery threshold reached; relay control is disabled")
        elif not inhibited() and reserve_cycle(time.time()):
            power_cycle()
            return 0
    return count


def main() -> None:
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    failures = 0
    if RELAY_ENABLED:
        set_relay(False)
    LOG.info(
        "Watching %s every %ds; relay GPIO%d enabled=%s",
        TARGET_HOST,
        CHECK_INTERVAL_SECONDS,
        RELAY_GPIO,
        RELAY_ENABLED,
    )
    while True:
        started = time.monotonic()
        failures = check_once(failures)
        elapsed = time.monotonic() - started
        time.sleep(max(1, CHECK_INTERVAL_SECONDS - elapsed))


if __name__ == "__main__":
    main()
