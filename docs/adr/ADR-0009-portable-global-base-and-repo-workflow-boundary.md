# ADR-0009: Portable Global Base And Repo Workflow Boundary

## Status

Accepted

## Decision Type

- control-surface
- migration

## Owners

- workflow owner

## Date

- 2026-04-04

## Context

Workflow V2 is now repo-first.

This repo already treats these surfaces as repo-specific governance:

- root `AGENTS.md`
- repo `.codex/config.toml`
- repo `.codex/agents/*.toml`
- tracked execution docs under `docs/execution/`
- workflow scripts under `scripts/workflow/`
- ADRs under `docs/adr/`

But the full install bridge still exports repo-owned sources into `~/.codex`:

- root `AGENTS.md` becomes `~/.codex/AGENTS.md`
- repo `.codex/agents/*.toml` become `~/.codex/agents/*.toml`

That blurs the boundary between portable user defaults and repo governance.

Current Codex docs describe:

- `~/.codex/AGENTS.md` as reusable global guidance
- repo `AGENTS.md` as project-specific instructions layered after the global file
- project `.codex/config.toml` as a trusted-project override

The bridge therefore needs an explicit two-layer model:

1. a portable global base for managed `~/.codex` files
2. a repo workflow kit that stays repo-specific

## Decision

Adopt this two-layer model.

- Portable global base:
  - installer-owned files under `package/codex-home/`
  - includes the managed global `AGENTS.md`, bridge helper files, and the installer-owned workflow fragment that still makes sense globally
  - must stay free of repo-path-aware workflow instructions
- Repo workflow kit:
  - root `AGENTS.md`
  - repo `.codex/`
  - tracked execution docs
  - workflow scripts
  - ADRs and repo workflow rules
  - remains repo-specific and trusted-clone scoped

For the full install profile:

- stop exporting root `AGENTS.md` into `~/.codex/AGENTS.md`
- stop exporting repo `.codex/agents/*.toml` directly into `~/.codex/agents/*.toml`
- instead, install `~/.codex` sources from installer-owned files under `package/codex-home/`
- keep managed target paths stable where practical so reinstall and uninstall safety continue to rely on the manifest-and-backup model

For the trusted repo path:

- keep repo `.codex/` as the canonical Codex app surface for this repo
- keep root `AGENTS.md` as repo policy, not global guidance

## Decision Record Discipline

- This ADR records the boundary between the portable global layer and the repo-specific workflow kit.
- The workflow owner owns keeping this ADR current when install behavior or the bridge contract changes.
- The active plan, review report, test report, and release-rollout note for `workflow-v2-review` should all trace back to this ADR.

## Affected Surfaces

- `package/install-spec.json`
- `package/codex-home/AGENTS.md`
- `package/codex-home/agents/*.toml`
- `package/codex-home/config.workflow.toml`
- `package/codex-home/README.md`
- `scripts/package_manager.py`
- `README.md`
- `AGENTS.md`
- `.codex/README.md`
- `docs/codex-app-workflow.md`
- `tests/test_package_manager.py`
- `tests/test_workflow_integrity.py`

## Tradeoffs

What gets better:

- the full install stops leaking repo-specific workflow rules into unrelated repos
- the global layer becomes explicit and installer-owned
- the trusted-clone path stays cleanly canonical for this repo
- reinstall and uninstall can keep using the existing manifest-and-backup model

What gets worse:

- the bridge owns more explicit files under `package/codex-home/`
- some helper definitions may now exist in both repo and installer-owned forms
- docs and tests need to be more explicit about what is portable versus repo-specific

Rejected alternatives:

- keep exporting root `AGENTS.md` globally
- keep exporting repo `.codex/agents/*.toml` globally without declaring them portable installer-owned surfaces
- generate a portable global file by filtering repo policy at install time
- silently drop global `AGENTS.md` management without redefining the full install contract

## Rollout And Rollback

- Rollout owner: workflow owner
- Rollback owner: workflow owner
- Rollback action: revert the installer-owned global base files, install-spec updates, docs, tests, and this ADR together
- Reversibility limits: users who reinstall onto the new bridge may need to rerun install or uninstall if a rollback happens after the source-family swap

## Observability And Stop Conditions

- Signals to watch:
  - `./scripts/install.sh --dry-run`
  - `python3 -m unittest tests.test_package_manager -v`
  - `python3 -m unittest tests.test_workflow_integrity -v`
  - manifest entries and installed symlink targets observed in package-manager tests
- Stop condition:
  - stop or roll back if docs, install summaries, and tests no longer agree on which files are portable-global versus repo-specific
- Expected failure modes:
  - repo-path-aware instructions leak into the portable global `AGENTS.md`
  - the manifest still points `~/.codex` targets at repo-owned sources
  - reinstall from the current v2 bridge leaves stale managed sources behind
  - uninstall stops restoring user-owned backups

## Compatibility And Migration

- Trusted repo behavior must stay stable.
- The full install profile remains available.
- `botbrigade-only` remains helper-light and should stay unchanged by this boundary fix.
- Reinstall must safely migrate both:
  - legacy v1 installs that used older packaged helper names
  - current v2 installs that point `~/.codex` at repo-owned sources
- Uninstall must keep restoring user-owned backups or removing managed files cleanly.

## Revisit Trigger

- Revisit this ADR if:
  - Codex introduces a better official packaging model for portable global defaults
  - the project decides to remove the full install bridge entirely
  - the portable global helper set diverges enough from repo helpers that it needs a separately maintained contract
