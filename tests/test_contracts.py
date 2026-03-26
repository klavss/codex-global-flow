from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from control_repo import ValidationError, load_json, validate_schema  # noqa: E402


class PacketContractTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]
        self.contracts = self.root / "workflow" / "contracts"
        self.invalid = self.root / "tests" / "fixtures" / "invalid"

    def test_valid_examples_pass(self) -> None:
        valid_pairs = [
            ("plan.packet.v0.schema.json", "plan.valid.json"),
            ("review.packet.v0.schema.json", "review.valid.json"),
            ("test.packet.v0.schema.json", "test.valid.json"),
            ("final.packet.v0.schema.json", "final.valid.json"),
        ]
        for schema_name, example_name in valid_pairs:
            with self.subTest(schema=schema_name):
                schema = load_json(self.contracts / schema_name)
                example = load_json(self.contracts / "examples" / example_name)
                validate_schema(schema, example)

    def test_invalid_examples_fail(self) -> None:
        invalid_pairs = [
            ("plan.packet.v0.schema.json", "plan.missing_version.json"),
            ("plan.packet.v0.schema.json", "plan.bad_packet_type.json"),
            ("review.packet.v0.schema.json", "review.extra_field.json"),
            ("review.packet.v0.schema.json", "review.missing_scope.json"),
            ("test.packet.v0.schema.json", "test.bad_level.json"),
            ("test.packet.v0.schema.json", "test.missing_commands.json"),
            ("final.packet.v0.schema.json", "final.bad_verdict.json"),
            ("final.packet.v0.schema.json", "final.missing_follow_up.json"),
        ]
        for schema_name, example_name in invalid_pairs:
            with self.subTest(schema=schema_name, example=example_name):
                schema = load_json(self.contracts / schema_name)
                example = load_json(self.invalid / example_name)
                with self.assertRaises(ValidationError):
                    validate_schema(schema, example)

    def test_unsupported_schema_keyword_fails(self) -> None:
        schema = {
            "type": "object",
            "properties": {
                "items": {
                    "type": "string",
                    "minLength": 1,
                }
            },
        }
        with self.assertRaises(ValidationError):
            validate_schema(schema, {"items": ""})

    def test_empty_upstream_artifacts_fail(self) -> None:
        schema = load_json(self.contracts / "plan.packet.v0.schema.json")
        example = load_json(self.contracts / "examples" / "plan.valid.json")
        example["upstream_artifacts"] = []
        with self.assertRaises(ValidationError):
            validate_schema(schema, example)

    def test_unsupported_schema_type_fails(self) -> None:
        with self.assertRaises(ValidationError):
            validate_schema({"type": "number"}, "x")


if __name__ == "__main__":
    unittest.main()
