# Plan

## Objective

Verified:
- Implement Phase 1 of Workflow V2 by replacing the split or fragile working-memory model with one tracked, durable artifact system that supports worktrees, handoff, interruption recovery, and multi-agent collaboration.

## Tier And Entry Check

- Task ID: `workflow-v2-review`
- Selected tier: `T2`
- Why this tier: the slice changes workflow rules, tracked artifact ownership, compatibility shims, templates, enforcement behavior, and maintainer-facing documentation
- Why a lower tier is not enough: the blast radius crosses architecture, control surfaces, migration shims, and proof expectations
- Owner: main Codex write lane
- Isolation expectation: keep one owner in the write lane; record `single-thread fallback` because helper agents cannot be spawned unless the user explicitly asks for delegation
- Execution packet: `docs/execution/tasks/workflow-v2-review`

## Accepted Execution Brief

Verified:
- Reuse the existing `docs/execution/` and `docs/adr/` structure as the canonical tracked artifact system instead of inventing a second model.
- Remove or neutralize any remaining live guidance that treats ignored files or root shims as shared workflow memory.
- Strengthen the templates, scripts, and tests so the canonical artifact model is operational, resumable, and auditable.
- Preserve lightweight `T0` behavior and the top-level local packet mode for one narrow local non-trivial slice.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The accepted scope is clear enough to update docs, scripts, tests, and shims without reopening broader workflow design.
- The shared memory story is singular: tracked `docs/execution/` plus `docs/adr/` are canonical, and `.botbrigade/` is scratch only.
- The proof plan is concrete enough to show the contract change is real, not only described.

## Success Criteria

| Acceptance criterion | Planned evidence | Evidence owner | Status |
| --- | --- | --- | --- |
| Every live workflow surface treats tracked execution docs as the canonical shared memory and `.botbrigade/` as scratch only. | Updated `AGENTS.md`, `README.md`, `.agents/skills/botbrigade/**`, `.codex/README.md`, and repo docs. | owner | `in_progress` |
| Root compatibility shims no longer act like active boards. | `CURRENT_WORK.md` and `BACKLOG.md` become migration pointers instead of live task memory. | owner | `planned` |
| The execution templates are operational enough for handoff and interruption recovery. | Updated templates plus integrity tests that check the required sections and guidance. | owner | `planned` |
| Workflow scripts and checks reinforce the canonical packet model instead of scratch-first behavior. | Updated `setup-worktree.sh`, `validate-worktree.sh`, `workflow_guard.py`, and enforcement tests. | owner | `planned` |
| The repo can prove the contract with tests and workflow checks. | Workflow guard scripts plus targeted repo tests and, if practical, the full suite. | owner | `planned` |

## Constraints And Assumptions

Verified:
- Keep the slice focused on workflow-contract surfaces, not unrelated product or package cleanup.
- Preserve lightweight behavior for `T0` tasks.
- Keep compatibility shims explicit instead of silently removing them.
- Do not rely on ignored scratch notes for any shared continuity claim.

Inferred:
- The strongest path is to harden the current tracked artifact model rather than replacing it again.
- Updating ADR-0001 is sufficient for the durable Phase 1 decision record; a new ADR is not required unless the scope expands beyond canonical artifact ownership.

## Non-Goals

- No new recurring automation schedules.
- No new global-install redesign beyond the docs and checks needed to keep the artifact model honest.
- No attempt to archive or normalize every historical execution packet in this slice.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| major architecture decision | the slice finalizes the canonical tracked-memory contract and the role of compatibility shims | local ADRs, design docs, workflow docs, and scripts | owner | `done` |
| migration or data-model change | root shims, task packets, and scratch semantics are part of repo migration behavior | local docs, templates, and enforcement scripts | owner | `done` |
| testing-strategy uncertainty | the repo needs the smallest useful checks that prove template and script integrity | `tests/test_workflow_integrity.py`, `tests/test_workflow_enforcement.py`, and `scripts/workflow/workflow_guard.py` | owner | `done` |
| UX, DX, or operator-surface choice | README, setup scripts, and Codex app docs must explain canonical versus scratch behavior clearly | `README.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, and `docs/worktree-protocol.md` | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this slice changes the workflow contract, tracked artifact ownership, compatibility shims, and control-surface expectations
- Path: `docs/adr/ADR-0001-canonical-execution-artifacts.md`

## Rollback, Reversibility, And Observability

Verified:
- Roll back this slice by reverting the workflow docs, templates, scripts, integrity tests, and ADR-0001 together if the new contract proves confusing or overly strict.
- Stop and hold completion if the docs, scripts, and tests no longer agree on what is canonical.
- Required signals are passing `preflight`, `audit-workflow`, `commit-check`, `ship-check`, and the targeted workflow tests. Run the full suite if the changed surfaces end up broader than expected.

## Affected Surfaces

- `docs/execution/tasks/workflow-v2-review/working-memory.md`
- `docs/execution/tasks/workflow-v2-review/plan.md`
- `docs/execution/tasks/workflow-v2-review/research-note.md`
- `docs/execution/tasks/workflow-v2-review/review-report.md`
- `docs/execution/tasks/workflow-v2-review/test-report.md`
- `docs/execution/tasks/workflow-v2-review/release-rollout-note.md`
- `CURRENT_WORK.md`
- `AGENTS.md`
- `README.md`
- `docs/execution/README.md`
- `docs/execution/tasks/README.md`
- `docs/execution/templates/working-memory.md`
- `docs/execution/templates/plan.md`
- `docs/execution/templates/review-report.md`
- `docs/execution/templates/test-report.md`
- `docs/execution/templates/backlog.md`
- `docs/execution/templates/release-rollout-note.md`
- `docs/adr/ADR-template.md`
- `docs/adr/ADR-0001-canonical-execution-artifacts.md`
- `docs/worktree-protocol.md`
- `docs/codex-app-workflow.md`
- `.codex/README.md`
- `.agents/skills/botbrigade/SKILL.md`
- `.agents/skills/botbrigade/agents/openai.yaml`
- `.agents/skills/botbrigade/references/working-memory.md`
- `.agents/skills/botbrigade-plan/SKILL.md`
- `.agents/skills/botbrigade-review/SKILL.md`
- `scripts/workflow/setup-worktree.sh`
- `scripts/workflow/init-task-packet.sh`
- `scripts/workflow/validate-worktree.sh`
- `scripts/workflow/workflow_guard.py`
- `tests/test_workflow_integrity.py`
- `tests/test_workflow_enforcement.py`
- `tests/test_package_manager.py`

## Milestones And Review Loops

1. [ ] Refresh the active execution packet and ADR path for the Phase 1 slice.
2. [ ] Update the templates, shims, docs, skill references, and prompts so the tracked packet is the only durable shared memory model.
3. [ ] Tighten scripts and checks around task-packet integrity, resumability, and scratch-only `.botbrigade/` behavior.
4. [ ] Run workflow checks and targeted tests, then expand to the full suite if the final diff justifies it.
5. [ ] Refresh closeout artifacts with the exact evidence, migration notes, compatibility shims, and residual risks.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: none for this slice because the environment requires recorded `single-thread fallback`
- Useful slash commands: `/status`, `/diff`, `/review`
- Suggested branch: `codex/workflow-v2-review`
- Suggested worktree: `../worktrees/workflow-v2-review`
- Handoff or resume note: start with the tracked execution docs, then inspect the workflow templates, shims, scripts, and integrity tests together

## Validation Strategy

- Run the workflow guard scripts on the active task packet:
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-review`
  - `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-review`
  - `./scripts/workflow/commit-check.sh --task-id workflow-v2-review`
  - `./scripts/workflow/ship-check.sh --task-id workflow-v2-review`
- Run targeted test suites:
  - `python3 -m unittest tests.test_workflow_integrity -v`
  - `python3 -m unittest tests.test_workflow_enforcement -v`
  - `python3 -m unittest tests.test_package_manager -v`
- Run the full repo suite if the final changed-surface set still touches enough shared workflow or install behavior to justify it:
  - `python3 -m unittest discover -s tests -p 'test_*.py'`

## Docs, Rollout, And Deferred Impact

- This slice must refresh user-facing and maintainer-facing docs because it changes what is canonical, what is scratch, and how compatibility shims behave.
- No `CHANGELOG.md` update is currently expected because this repo does not use one as the live release-history surface.
- If the top-level local packet mode still feels ambiguous after this slice, defer any larger redesign to `docs/execution/backlog.md` instead of widening scope here.

## Resume Guide

- Start with `docs/execution/tasks/workflow-v2-review/working-memory.md` for the current milestone, decisions, and waiver.
- Then inspect the canonical artifact docs and templates together: `docs/execution/README.md`, `docs/execution/tasks/README.md`, and `docs/execution/templates/*`.
- Review the workflow-control surfaces next: `AGENTS.md`, `README.md`, `.agents/skills/botbrigade/**`, `.codex/README.md`, `docs/codex-app-workflow.md`, and `docs/worktree-protocol.md`.
- Finish with the enforcement surfaces: `scripts/workflow/setup-worktree.sh`, `scripts/workflow/validate-worktree.sh`, `scripts/workflow/workflow_guard.py`, `tests/test_workflow_integrity.py`, and `tests/test_workflow_enforcement.py`.
