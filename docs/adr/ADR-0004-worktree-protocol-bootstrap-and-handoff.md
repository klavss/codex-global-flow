# ADR-0004: Worktree Protocol, Bootstrap Scripts, And Handoff-Safe Task Packets

## Status

Accepted

## Date

2026-04-03

## Owners

- workflow owner

## Context

Workflow V2 already moved shared continuity into tracked execution docs.

That fixed the biggest `.botbrigade/` continuity problem, but the repo still lacked a practical operating protocol for:

- Codex app worktrees
- local-environment setup
- handoff between local and worktree
- repeated background work
- parallel non-trivial tasks

The remaining gap was operational, not philosophical.

Flat top-level execution docs are fine for one active local task, but they become awkward when multiple worktree-backed tasks may exist over time.

## Decision

The repo now standardizes these rules:

1. Use a worktree for `T2`, for parallel non-trivial work, for background writing automation, and for any task where handoff or rollback clarity matters.
2. Use a stable lower-case kebab-case task ID across the branch, worktree directory, and execution packet.
3. For worktree-backed or parallel non-trivial tasks, create a task packet under `docs/execution/tasks/<task-id>/`.
4. Keep `.botbrigade/` scratch-only even in worktrees.
5. Bootstrap new worktrees with repo-owned scripts instead of relying on undocumented local state.
6. Treat Codex app local-environment setup as recommended wiring around those scripts, not as a second hidden source of truth.

## Why This Option Won

- It keeps the shared workflow state in Git.
- It makes handoff work even when local scratch disappears.
- It keeps one owner in the write lane.
- It supports local, worktree, and automation-backed operation without inventing separate workflow systems.
- It avoids guessing undocumented Codex app config filenames while still giving users exact scripts and commands to wire into the app.

## Rejected Alternatives

### Keep only the top-level `docs/execution/*.md` packet forever

Rejected because it works poorly when several worktree-backed tasks need durable records over time.

### Make `.botbrigade/` worktree-aware and canonical again

Rejected because ignored files are still the wrong place for shared continuity.

### Check in a guessed Codex local-environment config file

Rejected because the official docs confirm the config exists inside `.codex/`, but the current published docs do not name the generated filename or schema.

## Consequences

Positive:

- worktree bootstrap becomes predictable
- handoff packets become durable
- branch, worktree, and packet naming line up
- background automation gets a safer operating story

Costs:

- the repo now has two valid execution-packet modes: the top-level packet for one local slice, and task packets for worktree-backed or parallel work
- users must learn one small naming convention

## Rollout And Rollback

Rollout:

- add worktree docs
- add bootstrap and validation scripts
- update AGENTS, BotBrigade, README, and tests

Rollback:

- revert the new task-packet and worktree protocol docs together
- keep the repo on the top-level packet-only model if the added operational structure proves too heavy

## Compatibility And Migration

- The top-level `docs/execution/*.md` packet remains valid for one active local non-trivial slice.
- Worktree-backed and parallel tasks should move to `docs/execution/tasks/<task-id>/`.
- The global install bridge is unaffected in this phase.

## Follow-Up

- Add cheap enforcement and drift checks for packet naming and worktree readiness in a later phase.
- Revisit whether the top-level packet should eventually become a thin index instead of a second active mode.
