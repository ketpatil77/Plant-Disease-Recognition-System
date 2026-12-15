import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "check_checkpoint.py"


class CheckpointCheckTest(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "test checkpoint.pt"

    def run_check(self, *args, env=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *map(str, args)],
            capture_output=True, text=True, env=env,
        )

    def test_missing_file(self):
        result = self.run_check(self.path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("not found", result.stderr)

    def test_directory_is_not_a_checkpoint(self):
        result = self.run_check(self.path.parent)
        self.assertEqual(result.returncode, 1)
        self.assertIn("Cannot read checkpoint", result.stderr)

    def test_empty_file(self):
        self.path.touch()
        result = self.run_check(self.path)
        self.assertEqual(result.returncode, 1)
        self.assertIn("empty", result.stderr)

    def test_lfs_pointer_with_lf_and_crlf(self):
        for eol in (b"\n", b"\r\n"):
            with self.subTest(eol=eol):
                self.path.write_bytes(eol.join([
                    b"version https://git-lfs.github.com/spec/v1",
                    b"oid sha256:" + b"0" * 64,
                    b"size 210409423",
                    b"",
                ]))
                result = self.run_check(self.path)
                self.assertEqual(result.returncode, 1)
                self.assertIn("Git LFS pointer", result.stderr)
                self.assertIn("git lfs pull", result.stderr)

    def test_model_path_environment_variable(self):
        self.path.write_bytes(b"PK\x03\x04synthetic")
        result = self.run_check(env={**os.environ, "MODEL_PATH": str(self.path)})
        self.assertEqual(result.returncode, 0)
        self.assertIn(str(self.path), result.stdout)
        self.assertIn("/api/health", result.stdout)


if __name__ == "__main__":
    unittest.main()
