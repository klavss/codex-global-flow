from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any


REQUIRED_DOCS: dict[str, dict[str, list[str]]] = {
    "README.md": {"contains": ["# Codex Global Flow", "## How It Works", "## Install", "## What Install Changes"]},
    "INSTALL.md": {"contains": ["# Install Codex Global Flow", "## Dry Run", "## Uninstall"]},
    "AGENTS.md": {"contains": ["canonical public source", "package/install-spec.json", "package_manager.py"]},
    "code_review.md": {"contains": ["# Code Review Policy", "## Always Check", "## This Repo Specifically"]},
    "docs/adr-0001-public-package.md": {"contains": ["# ADR 0001", "## Decision", "## Consequences"]},
    "docs/migration-and-compatibility.md": {"contains": ["# Migration And Compatibility", "## Role Mapping", "## Skill Mapping"]},
    "docs/publishing-checklist.md": {"contains": ["# Publishing Checklist", "## Required", "## Recommended"]},
    "docs/target-matrix.md": {"contains": ["# V1 Target Matrix", "## Supported In V1", "## Explicitly Deferred"]},
    "docs/future-integrations.md": {"contains": ["# Future Integrations", "## Services That Still Need Real Setup"]},
    "workflow/overview.md": {"contains": ["# Workflow System Overview", "## Core Pieces", "## Workflow Rules"]},
    "workflow/checklists/ready.md": {"contains": ["# Ready Checklist", "## Pass Conditions"]},
    "workflow/checklists/high-risk.md": {"contains": ["# High-Risk Planning Checklist", "## Safety"]},
    "workflow/checklists/final-ship.md": {"contains": ["# Final Ship Checklist", "## Confirm"]},
    "workflow/contracts/README.md": {"contains": ["# Draft Packet Envelopes", "draft v0"]},
    "workflow/contracts/json-schema-subset.md": {
        "contains": ["# Supported JSON Schema Subset", "The local validator does not implement full JSON Schema."]
    },
    "package/install-spec.json": {"contains": ["managed_links", "managed_tables", "managed_feature_keys"]},
    "package/codex-home/AGENTS.md": {"contains": ["$botbrigade", "$botbrigade-plan", "$botbrigade-review"]},
    "package/codex-home/config.workflow.toml": {"contains": ["[agents.plan_critic]", "[mcp_servers.sentry]", "[features]"]},
    "scripts/package_manager.py": {"contains": ["def install(", "def uninstall(", "def merge_config_text("]},
    "scripts/install.sh": {"contains": ["package_manager.py", "install"]},
    "scripts/uninstall.sh": {"contains": ["package_manager.py", "uninstall"]},
    ".agents/skills/botbrigade/SKILL.md": {"contains": ["# BotBrigade", "$botbrigade lead", "### Lead"]},
    ".agents/skills/botbrigade-plan/SKILL.md": {"contains": ["name: botbrigade-plan", "# botbrigade-plan"]},
    ".agents/skills/botbrigade-review/SKILL.md": {"contains": ["name: botbrigade-review", "# botbrigade-review"]},
    ".agents/skills/bb-plan/SKILL.md": {"contains": ["name: bb-plan", "Compatibility alias"]},
    ".agents/skills/bb-review/SKILL.md": {"contains": ["name: bb-review", "Compatibility alias"]},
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

TEXT_SUFFIXES = {".md", ".json", ".py", ".toml", ".yaml", ".yml", ".sh"}
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache"}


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


def validate_no_personal_paths(root: Path) -> None:
    users_prefix = "/" + "Users" + "/"
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_dir() or path.suffix == ".pyc":
            continue
        if path.name == "Makefile" or path.suffix in TEXT_SUFFIXES:
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            if re.search(re.escape(users_prefix) + r"[^/\s]+", content):
                relative = path.relative_to(root)
                raise ValidationError(f"{relative}: contains a personal absolute path")


def validate_install_spec(root: Path) -> None:
    spec_path = root / "package" / "install-spec.json"
    spec = load_json(spec_path)
    for link in spec["managed_links"]:
        source_path = root / link["source"]
        if not source_path.exists():
            raise ValidationError(f"install spec source missing: {link['source']}")
        if not link["target"].startswith("~/" ):
            raise ValidationError(f"install spec target must use ~/ prefix: {link['target']}")

    fragment_text = (root / spec["config"]["workflow_fragment"]).read_text(encoding="utf-8")
    for table in spec["config"]["managed_tables"]:
        if f"[{table}]" not in fragment_text:
            raise ValidationError(f"workflow config fragment missing table [{table}]")
    if "multi_agent" not in fragment_text:
        raise ValidationError("workflow config fragment missing multi_agent")


def validate_compatibility(root: Path) -> None:
    compatibility = load_json(root / "workflow" / "compatibility.json")
    migration_doc = (root / "docs" / "migration-and-compatibility.md").read_text(encoding="utf-8")
    skill_doc = (root / ".agents" / "skills" / "botbrigade" / "SKILL.md").read_text(encoding="utf-8")
    readme = (root / "README.md").read_text(encoding="utf-8")

    for role in compatibility["roles"]:
        display_name = role["display_name"]
        if display_name not in migration_doc or display_name not in skill_doc or display_name not in readme:
            raise ValidationError(f"compatibility role missing from docs or skill: {display_name}")
        for alias in role["legacy_aliases"]:
            if alias not in migration_doc or alias not in skill_doc:
                raise ValidationError(f"legacy alias missing from migration doc or skill: {alias}")

    for skill in compatibility["skills"]:
        primary = skill["primary"]
        if primary not in readme and primary not in migration_doc:
            raise ValidationError(f"skill mapping missing from docs: {primary}")
        for alias in skill["aliases"]:
            if alias not in readme and alias not in migration_doc:
                raise ValidationError(f"skill alias missing from docs: {alias}")
