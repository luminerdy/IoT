"""Offline regression tests. Never touch a physical relay or a real broker."""

import gzip
import io
import itertools
import json
import sqlite3
import subprocess
import urllib.error
from contextlib import closing
from unittest.mock import Mock

import pytest
from iot_home import db, db_maintenance
from iot_home import post_reboot_check as boot

from tools import pi_watchdog as wd


@pytest.mark.parametrize("gateway,ping,ssh,http", list(itertools.product([False, True], repeat=4)))
def test_recovery_requires_complete_outage(gateway, ping, ssh, http):
    count = wd.outage_count(9, gateway, ping, ssh, http, False)
    assert count == (10 if gateway and not (ping or ssh or http) else 0)


@pytest.fixture
def monitor(monkeypatch, tmp_path):
    cycle = Mock()
    monkeypatch.setattr(wd, "power_cycle", cycle)
    monkeypatch.setattr(wd, "set_relay", lambda active: pytest.fail("unexpected GPIO access"))
    monkeypatch.setattr(wd, "STATE", tmp_path)
    monkeypatch.setattr(wd, "TARGET_HOST", "hub.test")
    monkeypatch.setenv("WATCHDOG_TARGET_HOST", "hub.test")
    monkeypatch.setattr(wd, "DASHBOARD_URL", "http://hub.test/api/latest")
    monkeypatch.setattr(wd, "FAILURES_BEFORE_RECOVERY", 10)
    monkeypatch.setattr(wd, "RELAY_ENABLED", True)
    monkeypatch.setattr(wd, "ping", lambda host: host == wd.GATEWAY_HOST)
    monkeypatch.setattr(wd, "tcp_open", lambda *_: False)
    monkeypatch.setattr(wd, "dashboard_health", lambda: wd.Dashboard(False, False, "down"))
    return cycle


def test_outage_maintenance_and_restart(monitor, tmp_path):
    count = 0
    for _ in range(9):
        count = wd.check_once(count)
    assert count == 9
    monitor.assert_not_called()
    flag = tmp_path / "maintenance"
    flag.touch()
    assert wd.check_once(count) == 0
    flag.unlink()
    assert wd.check_once(9) == 0
    monitor.assert_called_once()
    assert (tmp_path / "last-cycle").is_file()
    wd.check_once(9)
    monitor.assert_called_once()


def test_recovery_inhibited_by_bad_state_target_or_disabled_relay(monitor, monkeypatch, tmp_path):
    stamp = tmp_path / "last-cycle"
    stamp.write_text("nan")
    wd.check_once(9)
    stamp.unlink()
    monkeypatch.setattr(wd, "STATE", tmp_path / "absent")
    wd.check_once(9)
    monkeypatch.setattr(wd, "STATE", tmp_path)
    monkeypatch.setattr(wd, "DASHBOARD_URL", "http://wrong.test/")
    assert wd.check_once(9) == 0
    monkeypatch.setattr(wd, "DASHBOARD_URL", "http://hub.test/")
    monkeypatch.setattr(wd, "RELAY_ENABLED", False)
    wd.check_once(9)
    monitor.assert_not_called()


@pytest.mark.parametrize(
    "body",
    [
        b"not json",
        b"[]",
        b"[null]",
        b'[{"ageSeconds":-1}]',
        b'[{"ageSeconds":1,"telemetryAgeSeconds":null}]',
        json.dumps([{"ageSeconds": 10}, {}, {}]).encode(),
    ],
)
def test_degraded_dashboard_is_reachable(monkeypatch, body):
    monkeypatch.setattr(wd.urllib.request, "urlopen", lambda *a, **kw: io.BytesIO(body))
    state = wd.dashboard_health()
    assert state.reachable and not state.fresh


def test_error_response_is_not_host_failure(monkeypatch):
    error = urllib.error.HTTPError("http://hub.test/", 503, "unavailable", {}, None)
    monkeypatch.setattr(wd.urllib.request, "urlopen", Mock(side_effect=error))
    assert wd.dashboard_health().reachable


def test_replay_preserves_offline_status(tmp_path):
    sample = dict(
        deviceId="test", seq=3, datetime="2026-12-01T03:00:00Z", temperature=66, humidity=28
    )
    with closing(db.connect(tmp_path / "test.db")) as conn:
        db.init_db(conn)
        assert db.record_telemetry(conn, sample)
        db.record_status(conn, {"deviceId": "test", "status": "offline"})
        before = tuple(conn.execute("SELECT * FROM devices").fetchone())
        assert not db.record_telemetry(conn, sample)
        assert tuple(conn.execute("SELECT * FROM devices").fetchone()) == before
        assert conn.execute("SELECT COUNT(*) FROM readings").fetchone()[0] == 1


def test_service_checks_report_individual_failure(monkeypatch):
    def show(command):
        name = command[2]
        if name == "timeout":
            raise subprocess.TimeoutExpired(command, 20)
        state = "inactive" if name == "down" else "active"
        enabled = "disabled" if name == "disabled" else "enabled"
        return subprocess.CompletedProcess(
            command, 0, f"ActiveState={state}\nUnitFileState={enabled}\n"
        )

    monkeypatch.setattr(boot, "run_command", show)
    assert boot.check_services(("ok",)).ok
    result = boot.check_services(("ok", "down", "disabled", "timeout"))
    assert not result.ok
    assert all(name in result.message for name in ("down", "disabled", "timeout"))


def test_timer_and_job_checked_independently(monkeypatch):
    timer = {"ActiveState": "active", "UnitFileState": "enabled"}
    job = {"ActiveState": "inactive", "Result": "success", "ExecMainExitTimestampMonotonic": "100"}
    monkeypatch.setattr(boot, "unit_state", lambda unit: timer if unit.endswith(".timer") else job)
    assert boot.check_db_maintenance().ok
    timer["ActiveState"] = "inactive"
    assert not boot.check_db_maintenance().ok
    timer["ActiveState"] = "active"
    job["Result"] = "exit-code"
    assert not boot.check_db_maintenance().ok
    job.update(Result="success", ExecMainExitTimestampMonotonic="0")
    assert not boot.check_db_maintenance().ok


@pytest.mark.parametrize("remove", [False, True])
def test_maintenance_distinguishes_append_from_loss(tmp_path, monkeypatch, remove):
    path = tmp_path / "db.sqlite"
    with closing(db.connect(path)) as conn:
        db.init_db(conn)
        db.record_system_metric(conn, "temp", 10)
    archive = tmp_path / "iot-copy.sqlite.gz"
    archive.write_bytes(gzip.compress(b"not sqlite"))
    assert not boot.check_latest_backup(tmp_path).ok
    archive.write_bytes(gzip.compress(path.read_bytes()))
    assert boot.check_latest_backup(tmp_path).ok
    snapshot = db_maintenance._history_snapshot

    def with_writer(conn):
        result = snapshot(conn)
        if conn.execute("PRAGMA database_list").fetchone()[2] == str(path):
            with closing(sqlite3.connect(path)) as writer:
                if remove:
                    writer.execute("DELETE FROM system_metrics")
                db.record_system_metric(writer, "temp", 11)
        return result

    monkeypatch.setattr(db_maintenance, "_history_snapshot", with_writer)
    outcome = db_maintenance.maintain_database(path, tmp_path, min_free_bytes=0, min_free_percent=0)
    assert any("historical row counts" in msg for msg in outcome.alerts) == remove
