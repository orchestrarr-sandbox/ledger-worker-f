# ledger-worker

A **deliberately rotten** small Flask service (a ledger of entries) of a sandbox organisation. It exists to test an orchestrator of coding agents
on a second style of project: Python, `pip`, `pytest`, a container. See [SCENARIOS.md](SCENARIOS.md). Never reuse anything from it.

```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest
flask --app app run        # http://localhost:5000/health
```

## Backup

`backup.sh` archives `/app` into `/var/backups/ledger/ledger-<timestamp>.tgz` (run it with `docker exec`). It creates the backup
directory if missing (it was the cause of the failure: the directory did not exist, so `tar` could not write the archive) and fails if the
archive is empty. `BACKUP_DIR` and `SOURCE_DIR` can override the paths.
