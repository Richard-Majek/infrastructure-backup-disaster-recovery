import hashlib
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "verify-backup.py"

class VerifyBackupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "demo.txt"
        self.data = b"synthetic backup fixture\n"
        self.path.write_bytes(self.data)
        self.digest = hashlib.sha256(self.data).hexdigest()

    def run_check(self, path, digest):
        return subprocess.run([sys.executable, str(SCRIPT), str(path), digest],
                              capture_output=True, text=True, timeout=5)

    def test_correct_hash(self):
        self.assertEqual(self.run_check(self.path, self.digest).returncode, 0)

    def test_corruption(self):
        self.path.write_bytes(self.data + b"changed")
        self.assertEqual(self.run_check(self.path, self.digest).returncode, 1)

    def test_invalid_digest(self):
        self.assertEqual(self.run_check(self.path, "not-a-digest").returncode, 2)

    def test_missing_file(self):
        self.assertEqual(self.run_check(self.path.with_name("missing"), self.digest).returncode, 2)

    def test_symlink(self):
        link = self.path.with_name("link")
        link.symlink_to(self.path)
        self.assertEqual(self.run_check(link, self.digest).returncode, 2)

    def test_fifo(self):
        fifo = self.path.with_name("fifo")
        os.mkfifo(fifo)
        self.assertEqual(self.run_check(fifo, self.digest).returncode, 2)

if __name__ == "__main__":
    unittest.main()
