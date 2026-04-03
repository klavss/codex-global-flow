# Codex Home Bridge

This folder is a compatibility bridge for the older full global install path.

## What Stays Canonical

- `AGENTS.md`
  - repo policy and gate rules
- `.codex/config.toml`
  - canonical repo-scoped Codex app wiring for trusted clones
- `.codex/agents/*.toml`
  - canonical Workflow V2 helper-role definitions
- `.agents/skills/*`
  - canonical skill source

## What This Folder Does

- ships `config.workflow.toml`, the installer-owned fragment that merges the helper registry and MCP bridge settings into `~/.codex/config.toml`
- keeps the full global install path usable for people who still want a managed global baseline
- stays narrow on purpose so the bridge does not become a second authoring surface
- is not the source of truth for new Workflow V2 authoring

## Status

- keep: the folder itself, because the full install path still needs a bridge
- bridge temporarily: `config.workflow.toml`
- migrate to repo-scoped surfaces: new helper-role authoring and workflow guidance
- deprecate: relying on this folder as the source of truth for new Workflow V2 behavior

Legacy helper names such as `plan_critic`, `reviewer`, `pr_explorer`, and `test_designer` are deprecated. Reinstalling updates managed bridge state to the canonical Workflow V2 names.
