Use beginner-friendly language. Explain tradeoffs clearly and keep examples short.

## Core Rules

- Use `$botbrigade` by default for non-trivial software work.
- Keep one owner in the write lane.
- Prefer clear, direct solutions over clever ones.
- Keep commits focused. Do not hide unrelated cleanup inside a feature change without saying so.
- When `.codex/workflow.toml` sets `collaboration.mode = "co-op"`, treat the configured remote trunk as code truth, run `./scripts/workflow/sync-check.sh start|end`, and stop on major drift.

## Tiers

- `T0`: small, reversible, low-blast-radius work
- `T1`: the default for multi-file, behavior, or tooling changes
- `T2`: workflow, config, architecture, migration, security, or other high-blast-radius work

Treat work as non-trivial when it spans multiple files or modules, changes shared behavior, changes architecture or schema, or needs careful validation.

## Packet Rule

- For `T1` and `T2`, use `docs/execution/tasks/<task-id>/` as the only shared execution memory.
- Keep `working-memory.md` and `plan.md` current before broad implementation continues.
- Update `test-report.md` when validation runs.
- Update `review-report.md` after meaningful review gates or at closeout.
- Use `research-note.md` only when current-source findings actually change the plan, proof, ADR path, or rollout story.
- Use `backlog.md` only for intentionally deferred work.
- Use `release-rollout-note.md` when maintainer-facing workflow or rollout behavior changes.
- Treat `.botbrigade/` as scratch only. If a note matters, copy it into the packet.

## Non-Trivial Flow

- Start non-trivial work with `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate` when possible.
- In `co-op` mode, run `./scripts/workflow/sync-check.sh start` before broad implementation and `./scripts/workflow/sync-check.sh end` before PR or closeout.
- Run `./scripts/workflow/preflight.sh --task-id <task-id>` before broad implementation.
- Classify drift as `none`, `minor`, or `major`.
- Reopen the plan if drift is `major`, proof no longer fits, or new boundaries are touched.
- Reopen architecture review when boundaries, shared contracts, workflow behavior, config shape, migration assumptions, or rollback assumptions change.
- Before final closeout, run `./scripts/workflow/ship-check.sh --task-id <task-id>`.

## Review And Proof

- Decide how the change will be proven before coding.
- Add or update the smallest useful tests for changed behavior. If no test is added, say why.
- Prefer the lowest test level that gives real confidence.
- Cover the happy path and at least one meaningful edge, failure, or regression case when practical.
- Keep acceptance criteria traceable to evidence in the plan, test report, and review report.
- Use read-only helper lanes for planning, clean-slate critique, architecture review, QA review, code review, docs research, and continuity when they are available.
- For `T1` and `T2`, run the clean-slate challenge before broad implementation when helper lanes are available.
- Same-thread self-critique does not satisfy the clean-slate gate.
- For `T2`, keep the clean-slate outcome explicit in `plan.md` as `passed` or `waived` before broad implementation starts.
- If isolated review is not available, record `single-thread fallback`, the waiver, and the reduced confidence.

## T2 Rules

- Require an ADR for architecture, dependency, control-surface, migration, or workflow-contract decisions.
- Require rollback, reversibility, and observability notes before broad implementation starts.
- Require a named rollback owner, rollback action, reversibility limits, stop condition, observability signals, and expected failure modes.
- Require a review report and a release-rollout note unless there is a clear waiver.

## Research Triggers

- Verify current docs and best practices when framework, library, tool, API, standards, or workflow behavior may have changed.
- Research is especially important for architecture choices, performance-sensitive work, security-sensitive work, migrations, testing-strategy uncertainty, and operator-surface choices.
- Prefer primary sources first.

## Editing Policy

- Prefer editing existing files in place.
- For localized changes, prefer patch-style edits such as `apply_patch` when available.
- Do not delete and recreate an existing file for small or moderate edits.
- Read the current file first and generate a minimal diff from the exact current contents.
- Preserve unrelated lines, comments, imports, formatting style, and line endings unless the task requires changing them.
- Only rewrite a whole file when the file is generated, tool-owned, broadly mechanical, or patch application fails because the file drifted.
- If a full rewrite is necessary, say why briefly.

## Doc Upkeep

- Before closing, check whether docs, examples, ADRs, or rollout notes need updates.
- If none are needed, say that explicitly.
- Use `docs/workflow.md` for the operator guide.
- Use `docs/task-packets.md` for the packet model.
