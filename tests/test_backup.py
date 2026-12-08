import glob
import os
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_backup_creates_non_empty_archive(tmp_path):
    target = tmp_path / "does" / "not" / "exist"
    env = dict(os.environ, BACKUP_DIR=str(target), SOURCE_DIR=ROOT)
    subprocess.run(["sh", os.path.join(ROOT, "backup.sh")], check=True, env=env)
    archives = glob.glob(str(target / "ledger-*.tgz"))
    assert len(archives) == 1
    assert os.path.getsize(archives[0]) > 0
