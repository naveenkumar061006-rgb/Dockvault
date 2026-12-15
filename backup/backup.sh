#!/bin/sh

set -eu

INTERVAL=${BACKUP_INTERVAL:-60}

echo "DockVault Backup Service Started"

while true
do
    TIMESTAMP=$(date +%Y-%m-%d_%H-%M-%S)

    BACKUP_FILE="/backup/files_$TIMESTAMP.tar.gz"

    echo "Creating backup: $BACKUP_FILE"

    tar -czf "$BACKUP_FILE.tmp" -C /source .

    mv "$BACKUP_FILE.tmp" "$BACKUP_FILE"

    echo "Backup completed successfully"

    find /backup -name "files_*.tar.gz" -mtime +1 -delete

    echo "Next backup after $INTERVAL seconds"

    sleep "$INTERVAL"
done
