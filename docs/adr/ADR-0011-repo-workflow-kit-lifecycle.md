# ADR-0011: Repo Workflow Kit Lifecycle

## Status

- Accepted

## Decision Type

- workflow-contract / control-surface / operator-surface

## Owners

- workflow owner

## Date

- 2026-04-04

## Context

- Workflow V2 is already repo-first.
- ADR-0009 already separates the trusted repo workflow kit from the portable global compatibility bridge.
- ADR-0010 already makes task packets under `docs/execution/tasks/<task-id>/` the canonical non-trivial packet model.
- The repo already has:
  - task-packet bootstrap under `./scripts/workflow/init-task-packet.sh`
  - worktree setup and validation under `./scripts/workflow/setup-worktree.sh` and `./scripts/workflow/validate-worktree.sh`
  - global install profiles under `scripts/package_manager.py install` and `uninstall`
- What is still missing is a first-class lifecycle for the repo workflow kit itself:
  - how to bootstrap the reusable repo workflow surfaces into a repo
  - how to validate that repo workflow setup
  - how to refresh that repo workflow setup later

Without that lifecycle, the workflow story is still missing a clear answer for repo bootstrap and repo-kit maintenance, even though task-packet init and global install already exist.

## Decision

- Add three repo workflow-kit lifecycle commands on `scripts/package_manager.py`:
  - `init`
  - `doctor`
  - `upgrade`
- Scope those commands to the repo workflow kit, not to per-task execution state and not to the user-global install bridge.
- Keep `./scripts/workflow/init-task-packet.sh` as the separate per-task and per-slice surface.
- Keep `install` and `uninstall` as the user-global compatibility install surfaces.
- Keep `install --profile botbrigade-only` as the BotBrigade-only install surface.

Meaning of the lifecycle commands:

- `init`
  - bootstrap or scaffold the reusable Workflow V2 repo kit into a repo
  - establish workflow-owned repo surfaces
  - do not create a task packet
- `doctor`
  - validate that the repo workflow setup is structurally healthy and still matches the Workflow V2 contract
  - do not replace `preflight.sh` for a live task
- `upgrade`
  - refresh the managed repo workflow-kit surfaces from a source checkout
  - do not behave like a global reinstall alias
  - do not overwrite live task-packet state

## Affected Surfaces

- `scripts/package_manager.py`
- `README.md`
- `AGENTS.md`
- `.codex/README.md`
- `docs/codex-app-workflow.md`
- `docs/execution/README.md`
- `docs/execution/tasks/README.md`
- `docs/worktree-protocol.md`
- `docs/workflow-enforcement.md`
- `package/codex-home/README.md`
- `tests/test_package_manager.py`
- `tests/test_workflow_integrity.py`

## Tradeoffs

- Better:
  - repo bootstrap, repo health checks, and repo-kit refresh now have one small explicit lifecycle
  - task-packet init keeps its current meaning instead of competing with a second `init`
  - the repo/global boundary stays explicit
  - the full install and BotBrigade-only install remain available without becoming the default answer for repo setup
- Worse:
  - `scripts/package_manager.py` now owns two related but different command families: repo lifecycle and global install
  - docs must be clearer about which commands operate on repo surfaces versus user-global surfaces
- Rejected alternatives:
  - alias `init` to `./scripts/workflow/init-task-packet.sh`
  - define `doctor` as only packet validation
  - define `upgrade` as just another spelling of `install`
  - build a hosted bootstrap service or broader packaging redesign

## Rollout And Rollback

- Roll out by updating the lifecycle commands, docs, tests, and active packet together.
- Roll back by reverting those same surfaces together if the lifecycle naming becomes confusing or the repo/global boundary blurs again.

## Compatibility And Migration

- The trusted repo path stays the preferred path for this repo.
- Task packets remain canonical for new `T1` and `T2` work.
- The full install bridge remains the compatibility path for managed `~/.codex` state.
- BotBrigade-only remains the smaller install option.
- This ADR adds a missing repo lifecycle. It does not redesign Workflow V2, remove the install bridge, or reopen the packet-model decision.
