# Execution Artifacts

Tracked execution artifacts are the canonical shared task memory. Use them for handoff, interruption recovery, worktrees, review continuity, and drift tracking.

## Canonical Location

- repo root: `docs/execution/`
- task packets: `docs/execution/tasks/<task-id>/`
- ADRs: `docs/adr/`

## Canonical Files

Create or refresh these tracked files from `docs/execution/templates/` when the task needs them:

- `working-memory.md`
  - tier, current gate, current milestone, decisions, drift, blockers, waivers, and next steps
- `plan.md`
  - accepted execution brief, implementation plan, acceptance criteria, evidence mapping, and validation strategy
- `research-note.md`
  - short current-source findings when research changes the accepted plan, proof, ADR path, or rollout story
- `test-report.md`
  - commands, behavior matrix, evidence trace, and known gaps
- `review-report.md`
  - clean-slate review mode, findings, routing, residual risk, and workflow-retro signals
- `backlog.md`
  - deferred items only
- `release-rollout-note.md`
  - workflow, install, migration, rollout, or maintainer-facing change notes when needed

Use the top-level packet for one active local non-trivial slice.

Use `docs/execution/tasks/<task-id>/` for worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work.

Create an ADR under `docs/adr/` when the task makes an architecture, dependency, control-surface, migration, workflow-contract, or helper-topology decision.

## Scratch Location

- repo root: `.botbrigade/`
- if there is no repo root, current working directory: `.botbrigade/`

`.botbrigade/` is scratch only. It can hold local notes, experiments, or temporary breakdowns, but it is not the shared source of truth. If anything in scratch matters to another agent or later resume, copy it into `docs/execution/` immediately.

## Writing Style

- Use `Verified:` for facts proven from repo evidence, docs, tests, or commands.
- Use `Inferred:` for best-effort reasoning that still might be wrong.
- Use `Pending:` for unanswered questions, blocked validations, or follow-up work.
- Keep artifacts short, current, and operational.

## Minimum Upkeep

- Create or refresh `working-memory.md` and `plan.md` for `T1` and `T2`.
- For worktree-backed or parallel non-trivial work, do that upkeep in `docs/execution/tasks/<task-id>/`.
- Update `working-memory.md` whenever the milestone, decision, drift, blocker, or next-step picture changes.
- Update `plan.md` whenever the accepted plan, scope, validation strategy, or affected surfaces change.
- Update `research-note.md` when a research trigger fires and the findings materially change the task.
- Update `test-report.md` after each meaningful validation run.
- Update `review-report.md` after each meaningful review gate or when review findings materially change.
- Update `release-rollout-note.md` when workflow, install, migration, rollout, or maintainer-facing guidance changes.
- Keep `backlog.md` strictly for deferred items.
- Record tracked waivers in `working-memory.md` with `Waiver ID`, `Gate`, `Why`, and `Risk accepted`.
- `T0` tasks stay lightweight; only create the tracked artifacts that materially help proof or handoff.

## Enforcement Commands

- `./scripts/workflow/preflight.sh`
  - strict pre-implementation gate for `T1` and `T2`
- `./scripts/workflow/audit-workflow.sh`
  - advisory stale-packet and drift check during execution
- `./scripts/workflow/commit-check.sh`
  - staged-change check before commit
- `./scripts/workflow/ship-check.sh`
  - final closeout check before push, merge, or PR creation
