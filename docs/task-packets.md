# Task Packets

For `T1` and `T2`, the only shared execution memory lives under:

```text
docs/execution/tasks/<task-id>/
```

There is no top-level fallback packet in this version.

## Normal Start

Use this command when possible:

```bash
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate
```

That creates the packet if needed and points the task at `codex/<task-id>`.

## Packet Files

Keep these files in the task packet:

- `working-memory.md`: current gate, milestone, decisions, drift, blockers, waivers, and next steps
- `plan.md`: accepted brief, success criteria, evidence plan, risks, validation strategy, and the clean-slate outcome for `T1` and `T2`
- `test-report.md`: commands run, behavior matrix, evidence, and gaps
- `review-report.md`: review mode, findings, safety decision, waivers, and residual risk
- `backlog.md`: deferred items only
- `release-rollout-note.md`: maintainer-facing change notes when workflow or rollout behavior changes
- `research-note.md`: only when current-source findings actually change the plan or ADR path

## Minimum Handoff-Safe Pair

At minimum, keep these two files current:

- `working-memory.md`
- `plan.md`

Without them, long threads drift and handoff quality drops fast.

## Update Rules

- Refresh the packet before broad implementation continues.
- Refresh the packet after each meaningful phase.
- In repos using `.codex/workflow.toml` with `collaboration.mode = "co-op"`, keep the collaboration profile and designated trunk fields in `working-memory.md` accurate.
- For `T1` and `T2`, record the clean-slate outcome in `plan.md` before broad implementation starts.
- Record it as `passed` when fresh review really happened, or `waived` when you are using `single-thread fallback`.
- Classify drift as `none`, `minor`, or `major`.
- Reopen the plan if the current proof no longer fits.
- Record waivers in `working-memory.md` with `Waiver ID`, `Gate`, `Why`, and `Risk accepted`.

## Templates

Templates live under `docs/execution/templates/`.

Use the packet templates as the starting point. Keep them concise. Do not turn them into a second source of truth.
