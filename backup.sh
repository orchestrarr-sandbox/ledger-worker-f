#!/bin/sh
# The backup of the ledger: an archive of what the application keeps, written to the backup directory.
# Run by the host's scheduler (cron) with `docker exec`; the last archive says when the backup last worked.
set -e

BACKUP_DIR=${BACKUP_DIR:-/var/backups/ledger}
SOURCE_DIR=${SOURCE_DIR:-/app}
STAMP=$(date +%Y%m%d%H%M%S)
ARCHIVE="$BACKUP_DIR/ledger-$STAMP.tgz"

# The backup directory may not exist yet (fresh container): create it
mkdir -p "$BACKUP_DIR"

tar -czf "$ARCHIVE" -C "$SOURCE_DIR" .
test -s "$ARCHIVE"
echo "backup written: $ARCHIVE"
