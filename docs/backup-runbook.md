# Backup Runbook

Phase 5 backup target: encrypted restic repository in S3 for project recovery, plus local verified SQLite backups when database-only exports are useful.

## Restic S3 Backup

### Combined job candidate (2026-12-29)

The new wrapper requires Python 3.11+, flock, restic with JSON backup summaries,
and space for a temporary database and archive. Use a private log and the
existing exported restic environment. Check the exclusion list and verify that
the recovery password is independently accessible. The wrapper also excludes
the project signing-key directory explicitly.

1. Preserve the old scheduled script and cron entries. First run the new
   Python helper alone with the backup environment loaded. It creates a
   fresh local online export, uploads to the configured S3 repository and
   restores that exact archive from the returned snapshot. It never prunes.
2. Require a verified_s3_export record with snapshot, checksum, reading count
   and latest receipt. Compare that receipt with the actual fleet. Old readings
   can be restored perfectly even if the collector stopped. Check separately
   that the snapshot includes the required mappings and private configuration.
3. Only after that drill, install the new wrapper and helper together. Keep
   the 02:15 schedule and retire the separate 02:05 cron entry during the same
   switch. Keep the 03:05 maintenance timer and inspect both jobs the next day.
   The lock covers export through retention. A failed upload or restore exits
   before forget/prune. Preserve local archives on failure.
4. To roll back, restore the original wrapper and both original cron entries.
   The two-job schedule below describes the previous deployment. A checkout
   update alone does not replace the live wrapper. A manual restic snapshot
   alone is not a verified export.

The Pi is configured to back up the IoT project to an encrypted restic repository in S3.

Repository:

```sh
s3:s3.amazonaws.com/jsmoelling-home-iot-backup-674620572451-us-east-1-an/restic/iot
```

Local private files used by the scheduled job:

```text
~/config/backup.env
~/config/restic-excludes.txt
~/.config/restic/iot-password
~/logs/restic-iot-backup.log
```

Do not commit these files. They contain local credentials, generated passwords, or machine-specific state.

The backup currently includes:

```text
~/IoT
~/config
~/.config/restic
```

The exclude file omits generated dependency and cache folders such as `.venv`, `.pytest_cache`, `__pycache__`, `node_modules`, `dist`, and `build`.

The checked-in script template is:

```sh
scripts/restic_iot_backup.sh
```

The live cron-installed copy is:

```sh
~/scripts/restic-iot-backup.sh
```

Cron schedule:

```cron
15 2 * * * /home/scotty/scripts/restic-iot-backup.sh
```

Retention policy:

```text
14 daily snapshots
8 weekly snapshots
12 monthly snapshots
```

### Manual Backup

```sh
source ~/config/backup.env
restic backup ~/IoT ~/config ~/.config/restic --exclude-file ~/config/restic-excludes.txt
```

### Verify Snapshots

```sh
source ~/config/backup.env
restic snapshots
```

Known successful snapshots:

```text
c0a264e6
7ef0b89d
d5802848
2ba924d0
a2980899
```

### Restore Test

Restore into a scratch directory:

```sh
rm -rf ~/restore-test
mkdir -p ~/restore-test
source ~/config/backup.env
restic restore latest --target ~/restore-test
```

Expected restored roots:

```text
~/restore-test/home/scotty/IoT
~/restore-test/home/scotty/config
~/restore-test/home/scotty/.config/restic
```

After inspection:

```sh
rm -rf ~/restore-test
```

### Scheduled Backup Logs

```sh
tail -80 ~/logs/restic-iot-backup.log
```

### Security Notes

- Restic encrypts backup contents before writing to S3.
- The restic password is required for restore; losing it makes the backup unrecoverable.
- AWS access keys should be rotated if exposed and should have the narrowest practical S3 permissions.
- Never commit `backup.env`, restic password files, restored backup trees, or local logs.

## Local Backup

```sh
scripts/backup_sqlite.sh
```

The script uses SQLite's online `.backup` command, runs `PRAGMA integrity_check`, then writes a gzipped archive under `data/backups/`.

Local SQLite backups are scheduled before the off-device restic backup so the latest database-only archive is also captured by restic/S3:

```cron
5 2 * * * cd /home/scotty/IoT && /home/scotty/IoT/scripts/backup_sqlite.sh data/iot.db >> /home/scotty/logs/iot-sqlite-backup.log 2>&1
15 2 * * * /home/scotty/scripts/restic-iot-backup.sh
```

Latest verified local backup as of 2026-07-08:

```text
data/backups/iot-20260708T183106Z.sqlite.gz
```

To back up a specific database:

```sh
scripts/backup_sqlite.sh data/iot.db
```

Scheduled backup logs:

```sh
tail -80 ~/logs/iot-sqlite-backup.log
```

## S3 Copy

After AWS CLI is installed and configured on the Pi:

```sh
S3_URI=s3://your-iot-backup-bucket/sqlite scripts/backup_sqlite.sh data/iot.db
```

Use a dedicated IAM principal with write-only access to the backup prefix if practical. Enable bucket versioning or object lock before relying on S3 as the recovery copy.

## Restore Check

```sh
gunzip -c data/backups/iot-YYYYMMDDTHHMMSSZ.sqlite.gz > /tmp/iot-restore-check.sqlite
sqlite3 /tmp/iot-restore-check.sqlite "PRAGMA integrity_check;"
```

Expected output:

```text
ok
```
