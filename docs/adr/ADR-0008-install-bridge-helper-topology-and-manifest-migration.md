# ADR-0008: Install Bridge Helper Topology And Manifest Migration

## Status

Accepted

## Date

`2026-04-03`

## Owners

- workflow owner

## Context

Workflow V2 already made the repo-local surfaces canonical:

- `AGENTS.md`
- `.codex/config.toml`
- `.codex/agents/*.toml`
- `.agents/skills/*`
- tracked execution docs under `docs/execution/`

The remaining shipped mismatch was the full global install bridge.

It still installed legacy helper names such as:

- `plan_critic`
- `reviewer`
- `test_designer`
- `pr_explorer`

That no longer matched the repo-local Workflow V2 contract, which now uses:

- `planner`
- `clean_slate_reviewer`
- `architecture_reviewer`
- `implementation_worker`
- `code_reviewer`
- `qa_reviewer`
- `docs_researcher`
- `context_keeper`
- `workflow_steward`

The bridge therefore needed two things at the same time:

1. fresh installs should use the canonical Workflow V2 helper topology
2. reinstall over an older bridge should migrate safely instead of leaving stale managed files or tables behind

## Decision

Use the full install path as a compatibility bridge, but align it to the canonical Workflow V2 helper topology.

- Fresh full installs now manage the canonical helper names.
- The packaged workflow fragment now registers the canonical helper tables.
- The installer now performs manifest-aware migration during reinstall:
  - obsolete managed link targets are retired
  - obsolete managed config tables and feature keys are stripped from the live config
  - user-owned backups for obsolete targets or config sections are restored when they exist
- The bridge remains secondary to repo-local `.codex/`, but it is now coherent again for GitHub clone-and-install usage.

## Tradeoffs

### Benefits

- the shipped full install path now matches the documented Workflow V2 contract
- fresh installs and trusted-clone usage now point at the same helper names
- upgrade and uninstall stay honest about user-owned backups

### Costs

- the installer migration logic is more complex than the original static link set
- the repo still keeps package-specific compatibility surfaces that are not the authoring source of truth

## Rollout And Rollback

Roll out by:

1. updating the install spec and packaged workflow fragment
2. migrating the package manager to retire obsolete managed targets safely
3. updating package tests and install docs

Roll back by reverting the install-spec change, migration logic, tests, and docs together if the migration proves unsafe.

## Compatibility And Migration

- repo-local `.codex/` stays canonical
- full install remains optional
- reinstall is the supported path for migrating older full installs to canonical helper names
- uninstall should still restore original backed-up state after the migration

## Revisit Trigger

Revisit this ADR if:

- the package bridge becomes generated instead of hand-maintained
- the project drops the full global install path entirely
- a future Codex packaging model makes this compatibility layer unnecessary
