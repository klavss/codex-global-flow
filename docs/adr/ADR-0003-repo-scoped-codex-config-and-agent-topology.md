# ADR-0003: Repo-Scoped Codex Config And Agent Topology

## Status

Accepted

## Date

2026-04-03

## Owners

- workflow owner
- repo maintainers

## Context

Phase 2 made the workflow contract clearer, but the Codex app path was still under-expressed inside the repo itself.

The repository already had:

- tracked execution docs
- BotBrigade skills under `.agents/skills/`
- a packaged global install flow under `package/codex-home/`

But it still lacked a repo-scoped `.codex/` contract that told the Codex app:

- which custom agents exist
- how narrow each agent should be
- which skills should be visible in a trusted clone
- which helper lanes belong to which workflow gates

At the same time, the installer still uses a simple manifest model. Renaming or replacing the old globally-installed helper tables too aggressively could leave stale managed helper config behind for existing users.

## Decision

Make repo-scoped `.codex/` the canonical Codex app surface for Workflow V2.

Specifically:

- add `.codex/config.toml` as the primary repo-scoped Codex config
- add `.codex/agents/*.toml` for the canonical Workflow V2 agent set
- register the repo-local BotBrigade skills from `.codex/config.toml`
- keep `.agents/skills/*` as the canonical skill source
- keep `package/codex-home/*` as a temporary compatibility bridge for the current global install flow
- do not force the full-install bridge to rename or replace its existing helper tables in this phase

## Consequences

Positive:

- The trusted-repo Codex app path now works without a global install.
- The workflow stages now map to explicit repo-scoped agents.
- The write lane stays singular by default because all reviewer, research, context, and workflow-steward lanes are read-only.
- The repo can evolve its app-facing workflow without making global config the source of truth.

Tradeoffs:

- There is a temporary naming split between repo-scoped canonical agents and the older globally-installed bridge helpers.
- The bridge can still drift if it is not kept honest by tests and docs.
- Users must trust the repo for `.codex/config.toml` to load.

## Rejected Options

- Replace the global install helper topology immediately.
  - Rejected in this phase because the installer did not yet have manifest-migration support for safely renaming managed helper tables. That follow-up is now handled in ADR-0008.
- Keep relying on global `~/.codex` config as the main workflow surface.
  - Rejected because repo-first governance is the point of Workflow V2.
- Move the BotBrigade skills into `.codex/` and deprecate `.agents/skills/` right now.
  - Rejected because the skills already have a clear source path and the repo can register them through `.codex/config.toml` without another migration.

## Rollout And Rollback

Rollout:

- add `.codex/config.toml`
- add `.codex/agents/*.toml`
- update repo docs and skill references
- keep the global install bridge documented but secondary

Rollback:

- revert the `.codex/` additions and the related docs together if the trusted-repo path proves confusing or unsupported

Stop condition:

- hold the slice if `AGENTS.md`, `.codex/config.toml`, `.agents/skills/*`, and repo docs disagree about which surface is canonical

## Compatibility And Migration

- Trusted repo path is now the preferred path for this repo.
- Existing full-install users can keep using the bridge while the later installer migration work lands.
- The bridge remains uninstallable because this phase does not rename its managed tables yet.

## Follow-Up

- Follow through with manifest-aware migration before changing the global install helper names. This landed later in ADR-0008.
- Keep reducing duplicate package surfaces so repo-local sources stay authoritative.
