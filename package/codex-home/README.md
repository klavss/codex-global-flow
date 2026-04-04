# Codex Home Portable Global Base

This folder owns the installer-managed portable global base for the full install profile.

It still exists as a compatibility bridge relative to the repo-first Workflow V2 model, but the files here are now the explicit source for managed `~/.codex` state.

## Two Layers

| Layer | Owns | Must stay out |
| --- | --- | --- |
| portable global base | reusable `~/.codex` defaults and helper wiring that make sense across repos | repo-specific paths, task-packet rules, trusted-clone workflow scripts, and repo governance |
| repo workflow kit | root `AGENTS.md`, repo `.codex/`, tracked execution docs, workflow scripts, ADRs, and repo-only rules | global user defaults for unrelated repos |

## What This Folder Owns

- `AGENTS.md`
  - portable global guidance for `~/.codex/AGENTS.md`
- `agents/*.toml`
  - installer-owned helper definitions for `~/.codex/agents/*.toml`
- `config.workflow.toml`
  - installer-owned fragment that merges helper registration and MCP bridge settings into `~/.codex/config.toml`
- this README
  - the boundary and migration notes for the full install profile

## What Stays Repo-Specific

- root `AGENTS.md`
  - repo policy, tier rules, proof expectations, and repo governance
- repo `.codex/config.toml`
  - trusted-clone Codex wiring for this repo
- repo `.codex/agents/*.toml`
  - repo-scoped helper definitions for the trusted-clone path
- `docs/execution/`, `scripts/workflow/`, and `docs/adr/`
  - tracked repo workflow memory, enforcement, and decisions

## Practical Rule

- Keep this folder portable and installer-owned.
- If guidance needs repo-relative paths or repo-only workflow rules, move it back to repo surfaces instead of widening the global base.
- If a helper prompt no longer makes sense outside this repo, do not ship it globally without revisiting the bridge contract.
- Use `python3 scripts/package_manager.py install` or `install --profile botbrigade-only` for user-global install paths.
- Use `python3 scripts/package_manager.py init|doctor|upgrade` for the separate repo workflow kit lifecycle.

## Migration Notes

- Fresh full installs now source managed `~/.codex` files from this folder instead of from repo root `AGENTS.md` or repo `.codex/`.
- Reinstall remains the supported migration path for both legacy helper-name installs and the newer repo-backed global bridge.
- Uninstall should still restore user-owned backups or remove managed files cleanly.

Legacy helper names such as `plan_critic`, `reviewer`, `pr_explorer`, and `test_designer` remain deprecated. Reinstalling still migrates managed bridge state to the canonical Workflow V2 names.
