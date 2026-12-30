import gzip
import json
import sqlite3
import subprocess
from contextlib import closing
from pathlib import Path

import pytest

from scripts import verified_backup as job


@pytest.fixture
def home(tmp_path, monkeypatch):
    data = tmp_path / "IoT/data"
    data.mkdir(parents=True)
    with closing(sqlite3.connect(data / "iot.db")) as conn:
        conn.execute("CREATE TABLE readings (created_at TEXT)")
        conn.execute("INSERT INTO readings VALUES ('2026-12-01 02:00:00')")
        conn.commit()
    monkeypatch.setenv("RESTIC_REPOSITORY", "s3:example.test/bucket")
    return tmp_path


@pytest.mark.parametrize(
    "case", ["ok", "upload_failed", "missing_id", "wrong_object", "missing_file"]
)
def test_verify_exact_snapshot(home, monkeypatch, case):
    calls = []

    def restic(cmd, **kwargs):
        calls.append(cmd[1])
        assert kwargs["check"]
        if cmd[1] == "backup":
            assert str(home / "IoT/data/keys") in cmd
            if case == "upload_failed":
                raise subprocess.CalledProcessError(3, cmd)
            msg = {"message_type": "summary"}
            if case != "missing_id":
                msg["snapshot_id"] = "a" * 64
            return subprocess.CompletedProcess(cmd, 0, json.dumps(msg))
        assert cmd[:3] == ["restic", "dump", "a" * 64]
        if case == "missing_file":
            raise subprocess.CalledProcessError(1, cmd)
        archive = Path(cmd[3])
        assert archive.parent == home / "IoT/data/backups"
        kwargs["stdout"].write(b"wrong" if case == "wrong_object" else archive.read_bytes())

    monkeypatch.setattr(job.subprocess, "run", restic)
    if case == "ok":
        result = job.backup(home)
        assert result["readings"] == 1
        assert result["latest_receipt_utc"] == "2026-12-01 02:00:00"
        assert result["snapshot"] == "a" * 64
    else:
        with pytest.raises((RuntimeError, subprocess.CalledProcessError)):
            job.backup(home)
    assert calls == (["backup"] if case in {"upload_failed", "missing_id"} else ["backup", "dump"])
    assert len(list((home / "IoT/data/backups").iterdir())) == 1


def test_non_database_cannot_pass_even_with_matching_digest(tmp_path, monkeypatch):
    archive = tmp_path / "bad.gz"
    archive.write_bytes(gzip.compress(b"not a SQLite database"))

    def dump(cmd, **kwargs):
        kwargs["stdout"].write(archive.read_bytes())

    monkeypatch.setattr(job.subprocess, "run", dump)
    with pytest.raises(sqlite3.DatabaseError):
        job.verify_snapshot("b" * 64, archive, {"sha256": job.checksum(archive)})


def test_bad_source_preserves_prior_export(home, monkeypatch):
    data = home / "IoT/data"
    prior = data / "backups/iot-prior.sqlite.gz"
    prior.parent.mkdir()
    prior.write_bytes(b"previous")
    (data / "iot.db").write_bytes(b"invalid")
    monkeypatch.setattr(job.subprocess, "run", lambda *a, **kw: pytest.fail("unexpected upload"))
    with pytest.raises(sqlite3.DatabaseError):
        job.backup(home)
    assert prior.read_bytes() == b"previous"
    assert list(prior.parent.iterdir()) == [prior]
