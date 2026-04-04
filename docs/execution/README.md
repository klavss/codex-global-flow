# Execution Docs

Tracked execution docs are the canonical shared task memory for this repo.

Use them whenever work needs handoff, interruption recovery, worktree continuity, review continuity, or multi-agent collaboration. Local `.botbrigade/` notes may still exist, but they are scratch only.

## Canonical Files

- [`working-memory.md`](working-memory.md)
  - the live shared task snapshot: current gate, milestone, decisions, drift, blockers, waivers, and next steps
  - refresh whenever any of those change
- [`plan.md`](plan.md)
  - the accepted execution contract: objective, execution brief, success criteria, affected surfaces, validation plan, ADR path, rollback story, and resume guide
  - refresh before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change
- [`research-note.md`](research-note.md)
  - short current-source or repo-audit findings when research changes the accepted plan, proof, ADR path, or rollout story
  - skip it when research only confirms the existing plan and capture that in `plan.md` instead
- [`review-report.md`](review-report.md)
  - review mode, findings, milestone decision, merge or completion recommendation, residual risk, and workflow-retro signals
  - refresh after each meaningful review gate or at closeout
- [`test-report.md`](test-report.md)
  - commands, behavior matrix, acceptance trace, evidence, rollback checks, and remaining gaps
  - refresh after each meaningful validation run
- [`backlog.md`](backlog.md)
  - deferred items only
  - never use it as an active task board
- [`release-rollout-note.md`](release-rollout-note.md)
  - workflow, install, migration, rollout, rollback, or maintainer-facing notes when needed
- [`templates/`](templates/)
  - reusable templates for the tracked artifacts
- [`tasks/`](tasks/)
  - task packets for branch-backed, worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work

ADRs live under [`../adr/`](../adr/).

## Repo Lifecycle Versus Task Lifecycle

The repo workflow kit lifecycle is separate from task-packet lifecycle.

- Use `python3 scripts/package_manager.py init` to bootstrap repo workflow surfaces.
- Use `python3 scripts/package_manager.py doctor` to check repo workflow health.
- Use `python3 scripts/package_manager.py upgrade` to refresh repo workflow surfaces from a newer checkout.
- Use `./scripts/workflow/init-task-packet.sh --task-id <task-id> ...` when you are starting a real task packet.

## Active Packet Selection

Use one active packet per non-trivial task:

- `docs/execution/tasks/<task-id>/`
  - canonical active packet for `T1` and `T2`
  - if the current branch is `codex/<task-id>`, this packet is the active packet even before it is bootstrapped
- `docs/execution/*.md`
  - compatibility fallback only on non-task branches when no active task packet exists

Root `CURRENT_WORK.md` and root `BACKLOG.md` are compatibility pointers only. Do not put active task state there.

## Tier Rules

### T0 tasks

Keep the workflow lightweight.

- Create tracked execution docs only when they materially help proof, handoff, interruption recovery, or user communication.
- If nothing is deferred, do not touch the backlog.

### T1 tasks

Create or refresh these in the active task packet:

- `working-memory.md`
- `plan.md`
- `test-report.md`

Also create or refresh when needed:

- `review-report.md` after each meaningful prove-and-review gate or at closeout
- `research-note.md` when a research trigger fires and the findings may affect scope, proof, ADRs, or rollout
- `backlog.md` only for deferred items
- `release-rollout-note.md` when workflow, install, migration, rollout, or maintainer-facing guidance changes

### T2 tasks

Everything from `T1` applies in the active task packet, plus:

- `review-report.md` is mandatory
- an ADR is mandatory for architecture, dependency, control-surface, migration, workflow-contract, or helper-topology decisions
- rollback, reversibility, and observability notes must exist before broad implementation starts
- `release-rollout-note.md` is expected unless there is a clear waiver

## Resume Rule

A fresh agent should be able to resume from the working tree plus:

- the active `plan.md`
- the active `working-memory.md`
- the active `research-note.md` when research materially changed the live plan

If those files are not enough, the packet is not detailed enough yet.

## Scratch Rule

Use `.botbrigade/` only for optional local scratch. The workflow scripts do not depend on it, and they do not create it for you.

If anything in scratch matters to another agent or a later resume, copy it into the active tracked packet immediately.

## References

- [`../codex-app-workflow.md`](../codex-app-workflow.md)
- [`../worktree-protocol.md`](../worktree-protocol.md)
- [`../workflow-enforcement.md`](../workflow-enforcement.md)
- [`../workflow-research-and-retro.md`](../workflow-research-and-retro.md)
