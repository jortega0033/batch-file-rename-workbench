import importlib
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULES = "contracts workspace store rules inventory planner executor report server cli".split()


def run(*args):
    return subprocess.run([sys.executable, "-m", "batch_rename", *args], cwd=ROOT, capture_output=True, text=True)


class Smoke(unittest.TestCase):
    def test_modules_import(self):
        for m in MODULES:
            with self.subTest(m):
                importlib.import_module(f"batch_rename.{m}")

    def test_verify_fixtures_compiles(self):
        path = ROOT / "tests" / "verify_fixtures.py"
        compile(path.read_text(encoding="utf-8"), str(path), "exec")  # syntax check only, writes no .pyc

    def test_help_and_version(self):
        self.assertEqual(run("--help").returncode, 0)
        r = run("--version")
        self.assertEqual((r.returncode, r.stdout.strip()), (0, "batch_rename 0.0.0"))

    def test_stub_exits_non_zero(self):
        r = run("seed", "--workspace", "x")
        self.assertEqual(r.returncode, 1)
        self.assertIn("not implemented yet: see #2", r.stderr)


if __name__ == "__main__":
    unittest.main()
