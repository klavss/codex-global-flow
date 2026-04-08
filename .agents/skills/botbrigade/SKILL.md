---
name: botbrigade
description: Gate-driven coding protocol with one owner, tiered workflow control, explicit helper roles, isolated review, and evidence-based ship calls. Use when Codex is handling non-trivial software work such as multi-file changes, architecture decisions, migrations, framework-sensitive features, risky bug fixes, or tasks that must keep tests, docs, and release hygiene aligned.
---

# BotBrigade

Use this skill for non-trivial software work.

BotBrigade means:

- one owner in the write lane
- explicit `T0`, `T1`, and `T2` tiers
- tracked execution memory
- real challenge and review pressure
- evidence before forward motion

The canonical repo docs are:

- `AGENTS.md`
- `docs/workflow.md`
- `docs/task-packets.md`

## Default Behavior

If the user invokes `$botbrigade` without narrowing the scope:

1. classify the work as `T0`, `T1`, or `T2`
2. for `T1` and `T2`, use `docs/execution/tasks/<task-id>/` as the only shared memory
3. plan before broad implementation
4. for `T1` and `T2`, run the clean-slate challenge when helper lanes are available and record `passed` or `waived` in `plan.md`
5. run `./scripts/workflow/preflight.sh --task-id <task-id>` before broad implementation
6. implement one meaningful slice at a time
7. refresh proof and review artifacts before more work piles on
8. finish with `./scripts/workflow/ship-check.sh --task-id <task-id>`

If `.codex/workflow.toml` sets `collaboration.mode = "co-op"`, also run `./scripts/workflow/sync-check.sh start` before broad work and `./scripts/workflow/sync-check.sh end` before PR or closeout.

If the environment cannot provide isolated helper lanes, record `single-thread fallback`, the waiver, and the reduced confidence.

Same-thread self-critique does not satisfy the clean-slate gate.

## Surviving Helper Lanes

Use these read-only lanes when they are available and helpful:

- `planner`
- `clean_slate_reviewer`
- `architecture_reviewer`
- `qa_reviewer`
- `code_reviewer`
- `docs_researcher`
- `context_keeper`

Keep one owner in the write lane. Do not invent a second writer.

## Packet Rule

For `T1` and `T2`, keep the source of truth in `docs/execution/tasks/<task-id>/`.

At minimum, keep these current:

- `working-memory.md`
- `plan.md`

Also use:

- `test-report.md` for validation evidence
- `review-report.md` for review evidence
- `release-rollout-note.md` when maintainer-facing behavior changes
- `research-note.md` only when current-source findings actually change the plan or ADR path

`.botbrigade/` is scratch only.

## Core Rules

- Keep one owner mindset from start to finish.
- Use evidence over vibes.
- Read the repo before making claims about it.
- Reopen the plan when drift becomes `major` or the proof no longer fits.
- Reopen architecture review when boundaries, shared contracts, config shape, workflow behavior, or rollback assumptions change.
- Use current primary sources when framework, library, API, tooling, or best-practice guidance may have changed.
- Keep review lanes read-only.
- Prefer stopping or simplifying over pushing through a bad direction.
- In `co-op` mode, treat the configured remote trunk as code truth and stop when local state drifts away from it.

## Companion Skills

Use these when the user wants only one stage:

- `$botbrigade-plan`
- `$botbrigade-review`
