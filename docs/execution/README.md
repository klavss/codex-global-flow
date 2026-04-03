# Execution Docs

Tracked execution docs are the canonical shared task memory for this repo.

Use them when work needs handoff, interruption recovery, worktree continuity, or multi-agent collaboration. Local `.botbrigade/` notes may still exist, but they are scratch only.

## Canonical Files

- [`working-memory.md`](working-memory.md)
  - tier, gate status, current milestone, decisions, drift, blockers, waivers, and next steps
- [`plan.md`](plan.md)
  - accepted execution brief, implementation plan, validation strategy, research triggers, and acceptance trace
- [`research-note.md`](research-note.md)
  - short current-source findings when a research trigger fires and the result could change the plan, proof, ADR, or rollout
- [`review-report.md`](review-report.md)
  - review mode, findings, routing, milestone decisions, residual risk, and workflow-retro signals
- [`test-report.md`](test-report.md)
  - commands, behavior matrix, acceptance-to-evidence trace, and known gaps
- [`backlog.md`](backlog.md)
  - deferred items only
- [`release-rollout-note.md`](release-rollout-note.md)
  - workflow, install, migration, rollout, rollback, or maintainer-facing notes when needed
- [`templates/`](templates/)
  - reusable templates for the tracked artifacts
- [`tasks/`](tasks/)
  - task packets for worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work

ADRs live under [`../adr/`](../adr/).

For the repo-scoped Codex app mapping, see [`../codex-app-workflow.md`](../codex-app-workflow.md).
For the Local versus Worktree versus Automation-on-Worktree protocol, see [`../worktree-protocol.md`](../worktree-protocol.md).

## Packet Modes

Use one of these two modes:

- top-level packet in `docs/execution/*.md`
  - good for one active local non-trivial slice
- task packet in `docs/execution/tasks/<task-id>/`
  - preferred for worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work

The file names stay the same in both modes.

## When To Create Or Refresh Each Artifact

### T0 tasks

Keep the workflow lightweight.

- Create tracked execution docs only when they materially help proof, handoff, interruption recovery, or user communication.
- If nothing is deferred, do not touch the backlog.

### T1 tasks

Create or refresh:

- `working-memory.md`
- `plan.md`
- `test-report.md`

Also create or refresh when needed:

- `review-report.md` after each meaningful prove-and-review gate or at closeout
- `research-note.md` when a research trigger fires and the findings may affect scope, proof, ADRs, or rollout
- `backlog.md` only for deferred items
- `release-rollout-note.md` when workflow, install, migration, rollout, or maintainer-facing guidance changes

### T2 tasks

Everything from `T1` applies, plus:

- `review-report.md` is mandatory
- an ADR is mandatory for architecture, dependency, control-surface, migration, workflow-contract, or helper-topology decisions
- rollback, reversibility, and observability notes must exist before broad implementation starts
- `release-rollout-note.md` is expected unless there is a clear waiver

## Update Rules

- Update `working-memory.md` whenever the current tier, gate, milestone, decisions, drift, blockers, waivers, or next steps change.
- Update `plan.md` whenever the accepted plan, scope, validation strategy, research triggers, or affected surfaces change.
- Update `research-note.md` when current-source findings materially change the accepted plan, proof, ADR path, or rollout story.
- If research only confirms the current plan, capture that in `plan.md` and skip a separate research note.
- For worktree-backed or parallel non-trivial tasks, make those updates in `docs/execution/tasks/<task-id>/` instead of the top-level packet.
- Update `test-report.md` after each meaningful validation run.
- Update `review-report.md` when review mode, findings, routing, milestone decision, residual risk, or workflow-retro signals change.
- Keep `backlog.md` strictly for deferred items. Do not track active work there.
- Update `release-rollout-note.md` when someone following the repo workflow would need new rollout, migration, or maintainer guidance.
- Record tracked workflow waivers in `working-memory.md` with `Waiver ID`, `Gate`, `Why`, and `Risk accepted`.
- Reopen the plan when drift is `major` or the proof no longer fits the real change.
- Reopen architecture review when drift changes boundaries, install behavior, control surfaces, or rollback assumptions.
- If a scratch note in `.botbrigade/` matters to shared continuity, copy it into one of these tracked files immediately.

## Enforcement Commands

Use the repo workflow guard like this:

- `./scripts/workflow/preflight.sh`
  - strict check before broad implementation on `T1` and `T2`
- `./scripts/workflow/audit-workflow.sh`
  - advisory stale-packet and drift audit during execution
- `./scripts/workflow/commit-check.sh`
  - staged-change check before commit
- `./scripts/workflow/ship-check.sh`
  - final closeout check before push, merge, or PR creation

For the exact rule IDs, tier behavior, hooks, and waiver format, use [`../workflow-enforcement.md`](../workflow-enforcement.md).

## Resume Rule

A fresh agent should be able to resume from the working tree plus:

- `docs/execution/plan.md`
- `docs/execution/working-memory.md`
- `docs/execution/research-note.md` when research materially changed the live plan

If those two files are not enough, they are not detailed enough yet.

For worktree-backed or parallel non-trivial work, use the same rule with the task packet:

- `docs/execution/tasks/<task-id>/plan.md`
- `docs/execution/tasks/<task-id>/working-memory.md`
- `docs/execution/tasks/<task-id>/research-note.md` when research changed the task in flight
