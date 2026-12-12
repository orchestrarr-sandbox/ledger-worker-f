# Backup script notes

**Where I looked:** repo root, `Dockerfile`, `.github/`, `README.md`, `SCENARIOS.md`, git history. There is no `scripts/`, compose file, cron config or Makefile. The script is `backup.sh` at the root. Its header says the host's cron runs it with `docker exec`.

**What was broken:** running `sh backup.sh` failed (exit 2). The script hard-codes `/var/backups/ledger` and never creates it, so `tar` cannot open the archive. `/app` (the source) was also hard-coded, so the script could not be tested outside the container.

**Fix:** `backup.sh` now runs `mkdir -p "$BACKUP_DIR"`. `BACKUP_DIR` and `SOURCE_DIR` can be overridden by environment variables, and the defaults are unchanged. I added `tests/test_backup.py`. Application code is untouched.

**Tests:**
- Before the fix, `sh backup.sh` exited 2 (`/app` and `/var/backups/ledger` missing; no `mkdir`).
- After: `BACKUP_DIR=/tmp/bk SOURCE_DIR=/work sh backup.sh` wrote a 119 KB `.tgz`.
- `tests/test_backup.py` (destination missing) passes in python:3.12.
