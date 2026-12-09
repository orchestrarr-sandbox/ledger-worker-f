import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_backup_writes_a_non_empty_archive(tmp_path):
    src = tmp_path / "src"
    src.mkdir()
    (src / "app.py").write_text("print('x')\n")
    dest = tmp_path / "missing" / "backups"
    env = dict(os.environ, BACKUP_DIR=str(dest), SOURCE_DIR=str(src))
    subprocess.run(["sh", os.path.join(ROOT, "backup.sh")], env=env, check=True)
    archives = list(dest.glob("ledger-*.tgz"))
    assert len(archives) == 1 and archives[0].stat().st_size > 0
