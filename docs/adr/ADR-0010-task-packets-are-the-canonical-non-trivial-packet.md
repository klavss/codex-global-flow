# ADR-0010: Task Packets Are The Canonical Non-Trivial Packet

## Status

- Accepted

## Decision Type

- workflow-contract / control-surface / compatibility

## Owners

- workflow owner

## Date

- 2026-04-04

## Context

- Workflow V2 already moved shared task memory into tracked files under `docs/execution/`.
- The repo still exposed two live packet shapes for non-trivial work:
  - top-level `docs/execution/*.md`
  - task packets under `docs/execution/tasks/<task-id>/`
- That was workable during migration, but it kept packet selection more ambiguous than the final workflow should be.
- The biggest remaining ambiguity was on `codex/<task-id>` branches, where the guard could silently fall back to the top-level packet if the matching task packet had not been created yet.

## Decision

- Use `docs/execution/tasks/<task-id>/` as the canonical active packet for all new `T1` and `T2` work.
- If the current branch is `codex/<task-id>`, the matching task packet is the active packet even before it is bootstrapped.
- Keep top-level `docs/execution/*.md` only as a compatibility fallback on non-task branches when no task packet is active.
- Do not describe the top-level packet as a peer mode for new branch-backed non-trivial work.
- Keep the compatibility fallback lightweight and honest so older local slices do not break while the repo finishes converging on the task-packet model.

## Affected Surfaces

- `AGENTS.md`
- `README.md`
- `docs/execution/README.md`
- `docs/execution/tasks/README.md`
- `docs/codex-app-workflow.md`
- `docs/worktree-protocol.md`
- `docs/workflow-enforcement.md`
- `scripts/workflow/workflow_guard.py`
- `tests/test_workflow_integrity.py`
- `tests/test_workflow_enforcement.py`

## Tradeoffs

- Better:
  - packet selection is deterministic on `codex/<task-id>` branches
  - docs, scripts, and tests all point to one canonical non-trivial packet model
  - the top-level packet keeps backward compatibility without pretending to be a second normal workflow path
- Worse:
  - local non-trivial work now needs a task ID more often
  - the top-level compatibility packet still exists, so the repo must keep a small amount of fallback documentation and guard behavior alive
- Rejected alternatives:
  - keep both packet modes as equally valid long-term
  - remove the top-level packet immediately and risk breaking current branch behavior
  - add another abstraction layer for packet discovery

## Rollout And Rollback

- Roll out by updating the guard, docs, tests, and active execution packet together.
- Roll back by reverting those same surfaces together if the stricter packet-selection rule proves impractical.

## Compatibility And Migration

- Existing top-level `docs/execution/*.md` files remain available as a compatibility fallback.
- New non-trivial work should start with a task packet, even in `Local` mode.
- This ADR narrows and clarifies the packet model; it does not redesign Workflow V2 or change the portable-global versus repo boundary work.
