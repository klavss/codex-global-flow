from __future__ import annotations

import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from control_repo import ValidationError, render_outputs, write_outputs  # noqa: E402


class GeneratorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]
        self.fixture_input = self.root / "tests" / "fixtures" / "generator_input"
        self.fixture_expected = self.root / "tests" / "fixtures" / "generator_expected"

    def test_generator_matches_expected_output(self) -> None:
        outputs = render_outputs(self.fixture_input / "manifest.json")
        self.assertEqual(
            outputs[".github/copilot-instructions.md"],
            (self.fixture_expected / "copilot-instructions.md").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            outputs[".github/instructions/python.instructions.md"],
            (self.fixture_expected / "python.instructions.md").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            outputs[".github/instructions/docs.instructions.md"],
            (self.fixture_expected / "docs.instructions.md").read_text(encoding="utf-8"),
        )

    def test_generator_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            outputs = render_outputs(self.fixture_input / "manifest.json")
            write_outputs(root, outputs)
            first = (root / ".github" / "copilot-instructions.md").read_text(encoding="utf-8")
            write_outputs(root, outputs)
            second = (root / ".github" / "copilot-instructions.md").read_text(encoding="utf-8")
            self.assertEqual(first, second)

    def test_check_mode_detects_drift(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            outputs = render_outputs(self.fixture_input / "manifest.json")
            write_outputs(root, outputs)
            drift_path = root / ".github" / "copilot-instructions.md"
            drift_path.write_text("drift\n", encoding="utf-8")
            with self.assertRaises(ValidationError):
                write_outputs(root, outputs, check=True)

    def test_invalid_manifest_fails_without_partial_output(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            source_dir = Path(tmp_dir) / "input"
            source_dir.mkdir()
            shutil.copy(self.fixture_input / "base.md", source_dir / "base.md")
            bad_manifest = {
                "repository": {
                    "output": ".github/copilot-instructions.md",
                    "max_chars": 500,
                    "fragments": ["missing.md"],
                },
                "path_specific": [],
            }
            (source_dir / "manifest.json").write_text(json.dumps(bad_manifest), encoding="utf-8")
            with self.assertRaises(FileNotFoundError):
                render_outputs(source_dir / "manifest.json")


if __name__ == "__main__":
    unittest.main()
