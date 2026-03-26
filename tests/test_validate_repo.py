from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path


class ValidateRepoCommandTests(unittest.TestCase):
    def test_validate_repo_script_passes(self) -> None:
        root = Path(__file__).resolve().parents[1]
        result = subprocess.run(
            [sys.executable, "scripts/validate_repo.py"],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
        self.assertIn("Validation passed.", result.stdout)


if __name__ == "__main__":
    unittest.main()
