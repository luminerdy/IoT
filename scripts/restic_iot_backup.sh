#!/usr/bin/env bash
set -euo pipefail

LOG_FILE="${LOG_FILE:-$HOME/logs/restic-iot-backup.log}"
BACKUP_ENV="${BACKUP_ENV:-$HOME/config/backup.env}"
umask 077
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"

{
  echo "[$(date --iso-8601=seconds)] starting restic IoT backup"

  source "$BACKUP_ENV"

  exec 9>"$HOME/logs/restic-iot-backup.lock"
  flock -n 9 || { echo "Another backup is running"; exit 1; }
  EXCLUDE_FILE="${EXCLUDE_FILE:-$HOME/config/restic-excludes.txt}" \
    python3 "$HOME/IoT/scripts/verified_backup.py"

  restic forget \
    --keep-daily 14 \
    --keep-weekly 8 \
    --keep-monthly 12 \
    --prune

  echo "[$(date --iso-8601=seconds)] finished restic IoT backup"
} >> "$LOG_FILE" 2>&1
