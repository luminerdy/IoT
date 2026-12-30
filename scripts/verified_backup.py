"""Create a fresh SQLite export and prove recovery of that export from restic/S3."""

from __future__ import annotations

import gzip
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path


def inspect_database(path: Path) -> dict:
    uri = path.resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as conn:
        if conn.execute("PRAGMA integrity_check").fetchall() != [("ok",)]:
            raise RuntimeError("SQLite integrity check failed")
        count, latest = conn.execute("SELECT COUNT(*), MAX(created_at) FROM readings").fetchone()
        if not count or not latest:
            raise RuntimeError("no sensor history in export")
        return {"readings": count, "latest_receipt_utc": latest}


def checksum(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def export(root: Path) -> tuple[Path, dict]:
    data = root / "data"
    folder = data / "backups"
    folder.mkdir(mode=0o700, exist_ok=True)
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    archive = folder / f"iot-{stamp}.sqlite.gz"
    with tempfile.TemporaryDirectory(dir=folder) as stage:
        scratch = Path(stage) / "copy.sqlite"
        uri = (data / "iot.db").resolve().as_uri() + "?mode=ro"
        with (
            closing(sqlite3.connect(uri, uri=True)) as live,
            closing(sqlite3.connect(scratch)) as out,
        ):
            live.backup(out, pages=512)
        metadata = inspect_database(scratch)
        zipped = Path(stage) / "archive.gz"
        with scratch.open("rb") as source, gzip.open(zipped, "wb") as dest:
            shutil.copyfileobj(source, dest)
        metadata.update(archive=archive.name, sha256=checksum(zipped))
        # Expose only a complete file, and never overwrite an existing recovery point.
        if os.name == "nt":
            zipped.rename(archive)  # Windows rename refuses an existing destination.
        else:
            os.link(zipped, archive)
    return archive, metadata


def verify_snapshot(snapshot: str, archive: Path, metadata: dict) -> None:
    if not re.fullmatch(r"[0-9a-f]{8,64}", snapshot):
        raise ValueError("no usable restic snapshot ID")
    with tempfile.TemporaryDirectory(dir=archive.parent) as stage:
        copy = Path(stage) / "restored.gz"
        with copy.open("wb") as output:
            subprocess.run(
                ["restic", "dump", snapshot, archive.as_posix()],
                stdout=output,
                check=True,
                timeout=900,
            )
        if checksum(copy) != metadata["sha256"]:
            raise RuntimeError("restored archive checksum mismatch")
        db = Path(stage) / "restored.sqlite"
        with gzip.open(copy, "rb") as source, db.open("wb") as dest:
            shutil.copyfileobj(source, dest)
        restored = inspect_database(db)
        if any(metadata[k] != v for k, v in restored.items()):
            raise RuntimeError("restored SQLite history differs from export")


def backup(home: Path) -> dict:
    root = home / "IoT"
    archive, metadata = export(root)
    print(json.dumps({"local_export": metadata}), flush=True)
    if not os.environ.get("RESTIC_REPOSITORY", "").startswith("s3:"):
        raise RuntimeError("expected an S3 restic repository")
    result = subprocess.run(
        [
            "restic",
            "backup",
            "--json",
            str(root),
            str(home / "config"),
            str(home / ".config/restic"),
            "--exclude-file",
            os.environ.get("EXCLUDE_FILE") or str(home / "config/restic-excludes.txt"),
            "--exclude",
            str(root / "data/keys"),
        ],
        check=True,
        capture_output=True,
        text=True,
        timeout=3600,
    )
    messages = (json.loads(line) for line in result.stdout.splitlines() if line.strip())
    snapshots = [m.get("snapshot_id") for m in messages if m.get("message_type") == "summary"]
    if len(snapshots) != 1 or not snapshots[0]:
        raise RuntimeError("backup did not identify a unique new snapshot")
    snapshot = snapshots[0]
    verify_snapshot(snapshot, archive, metadata)
    return {**metadata, "snapshot": snapshot, "verified_utc": datetime.now(UTC).isoformat()}


if __name__ == "__main__":
    os.umask(0o077)
    print(json.dumps({"verified_s3_export": backup(Path.home())}))
