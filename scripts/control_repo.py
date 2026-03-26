from __future__ import annotations

import json
from pathlib import Path
from typing import Any


REQUIRED_DOCS: dict[str, dict[str, list[str]]] = {
    "README.md": {"contains": ["# Codex Global Flow", "## Goals", "## Non-Goals For V1", "## Quick Start"]},
    "AGENTS.md": {"contains": ["local overlay", "upstream BotBrigade", "code_review.md"]},
    "code_review.md": {"contains": ["# Code Review Policy", "## Always Check", "## This Repo Specifically"]},
    "docs/adr-0001-local-overlay.md": {"contains": ["# ADR 0001", "## Decision", "## Consequences"]},
    "docs/target-matrix.md": {"contains": ["# V1 Target Matrix", "## Supported In V1", "## Explicitly Deferred"]},
    "docs/future-integrations.md": {"contains": ["# Future Integrations", "## Services That Still Need Real Setup"]},
    "workflow/overview.md": {"contains": ["# Workflow Overlay Overview", "## Overlay Rules"]},
    "workflow/checklists/ready.md": {"contains": ["# Ready Checklist", "## Pass Conditions"]},
    "workflow/checklists/high-risk.md": {"contains": ["# High-Risk Planning Checklist", "## Safety"]},
    "workflow/checklists/final-ship.md": {"contains": ["# Final Ship Checklist", "## Confirm"]},
    "workflow/contracts/README.md": {"contains": ["# Draft Packet Envelopes", "These packet contracts are `draft v0`"]},
    "workflow/contracts/json-schema-subset.md": {"contains": ["# Supported JSON Schema Subset", "The local validator does not implement full JSON Schema."]},
    ".agents/skills/bb-plan/SKILL.md": {"contains": ["name: bb-plan", "# bb-plan"]},
    ".agents/skills/bb-review/SKILL.md": {"contains": ["name: bb-review", "# bb-review"]},
}

VALID_PACKET_MAP = {
    "plan.packet.v0.schema.json": "workflow/contracts/examples/plan.valid.json",
    "review.packet.v0.schema.json": "workflow/contracts/examples/review.valid.json",
    "test.packet.v0.schema.json": "workflow/contracts/examples/test.valid.json",
    "final.packet.v0.schema.json": "workflow/contracts/examples/final.valid.json",
}


class ValidationError(Exception):
    pass


SUPPORTED_SCHEMA_KEYS = {
    "type",
    "additionalProperties",
    "required",
    "properties",
    "items",
    "minItems",
    "const",
    "enum",
}

SUPPORTED_SCHEMA_TYPES = {"object", "array", "string", "boolean", "integer"}


def repo_root_from_here() -> Path:
    return Path(__file__).resolve().parents[1]


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_schema(schema: dict[str, Any], data: Any, location: str = "$") -> None:
    if location == "$":
        ensure_supported_schema_keywords(schema)

    schema_type = schema.get("type")
    if schema_type is not None and schema_type not in SUPPORTED_SCHEMA_TYPES:
        raise ValidationError(f"{location}: unsupported schema type '{schema_type}'")
    if schema_type == "object":
        if not isinstance(data, dict):
            raise ValidationError(f"{location}: expected object")
        required = schema.get("required", [])
        for key in required:
            if key not in data:
                raise ValidationError(f"{location}: missing required key '{key}'")
        if schema.get("additionalProperties") is False:
            allowed = set(schema.get("properties", {}).keys())
            for key in data:
                if key not in allowed:
                    raise ValidationError(f"{location}: unexpected key '{key}'")
        for key, subschema in schema.get("properties", {}).items():
            if key in data:
                validate_schema(subschema, data[key], f"{location}.{key}")
        return

    if schema_type == "array":
        if not isinstance(data, list):
            raise ValidationError(f"{location}: expected array")
        if "minItems" in schema and len(data) < schema["minItems"]:
            raise ValidationError(f"{location}: expected at least {schema['minItems']} item(s)")
        item_schema = schema.get("items", {})
        for index, item in enumerate(data):
            validate_schema(item_schema, item, f"{location}[{index}]")
        return

    if schema_type == "string":
        if not isinstance(data, str):
            raise ValidationError(f"{location}: expected string")
    elif schema_type == "boolean":
        if not isinstance(data, bool):
            raise ValidationError(f"{location}: expected boolean")
    elif schema_type == "integer":
        if not isinstance(data, int) or isinstance(data, bool):
            raise ValidationError(f"{location}: expected integer")

    if "const" in schema and data != schema["const"]:
        raise ValidationError(f"{location}: expected constant {schema['const']!r}")
    if "enum" in schema and data not in schema["enum"]:
        raise ValidationError(f"{location}: expected one of {schema['enum']!r}")


def ensure_supported_schema_keywords(schema: dict[str, Any], location: str = "$") -> None:
    for key, value in schema.items():
        if key not in SUPPORTED_SCHEMA_KEYS:
            raise ValidationError(f"{location}: unsupported schema keyword '{key}'")
        if key == "properties":
            for property_name, subschema in value.items():
                ensure_supported_schema_keywords(subschema, f"{location}.properties.{property_name}")
        elif key == "items" and isinstance(value, dict):
            ensure_supported_schema_keywords(value, f"{location}.items")


def validate_docs(root: Path) -> None:
    for relative_path, rules in REQUIRED_DOCS.items():
        path = root / relative_path
        if not path.exists():
            raise ValidationError(f"missing required doc: {relative_path}")
        content = path.read_text(encoding="utf-8")
        for needle in rules["contains"]:
            if needle not in content:
                raise ValidationError(f"{relative_path}: missing required content {needle!r}")


def validate_valid_packets(root: Path) -> None:
    contracts_dir = root / "workflow" / "contracts"
    for schema_name, example_relative in VALID_PACKET_MAP.items():
        schema = load_json(contracts_dir / schema_name)
        example = load_json(root / example_relative)
        validate_schema(schema, example)


def _compose_markdown(fragment_paths: list[Path]) -> str:
    pieces = []
    for fragment_path in fragment_paths:
        text = fragment_path.read_text(encoding="utf-8").strip()
        pieces.append(text)
    return "\n\n".join(pieces).strip() + "\n"


def _generated_comment() -> str:
    return "<!-- Generated by control_repo. Do not edit directly. -->\n"


def render_outputs(manifest_path: Path) -> dict[str, str]:
    manifest = load_json(manifest_path)
    base_dir = manifest_path.parent
    outputs: dict[str, str] = {}

    repo_config = manifest["repository"]
    repo_body = _compose_markdown([base_dir / fragment for fragment in repo_config["fragments"]])
    repo_text = _generated_comment() + "\n" + repo_body
    if len(repo_text) > repo_config["max_chars"]:
        raise ValidationError(f"{repo_config['output']}: exceeds max_chars")
    outputs[repo_config["output"]] = repo_text

    for path_config in manifest.get("path_specific", []):
        body = _compose_markdown([base_dir / fragment for fragment in path_config["fragments"]])
        output_text = (
            f"---\napplyTo: \"{path_config['apply_to']}\"\n---\n"
            f"{_generated_comment()}\n"
            f"{body}"
        )
        if len(output_text) > path_config["max_chars"]:
            raise ValidationError(f"{path_config['output']}: exceeds max_chars")
        outputs[path_config["output"]] = output_text

    return outputs


def write_outputs(root: Path, outputs: dict[str, str], check: bool = False) -> None:
    for relative_path, expected in outputs.items():
        path = root / relative_path
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if check:
            if current != expected:
                raise ValidationError(f"generated output drifted: {relative_path}")
            continue

        path.parent.mkdir(parents=True, exist_ok=True)
        tmp_path = path.with_suffix(path.suffix + ".tmp")
        tmp_path.write_text(expected, encoding="utf-8")
        tmp_path.replace(path)


def generate_instructions(root: Path, check: bool = False, manifest_relative: str = "workflow/instruction_fragments/manifest.json") -> None:
    manifest_path = root / manifest_relative
    outputs = render_outputs(manifest_path)
    write_outputs(root, outputs, check=check)
