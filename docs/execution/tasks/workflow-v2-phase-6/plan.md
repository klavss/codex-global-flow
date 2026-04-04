# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

## Objective

Verified:
- Implement Phase 6 of Workflow V2 by making the research loop, retro loop, recurring-audit path, and dogfooding proof feel complete, current, and easy to operate from the repo docs.

## Tier And Entry Check

- Task ID: `workflow-v2-phase-6`
- Selected tier: `T2`
- Why this tier: the slice changes workflow-control surfaces, maintainer-facing process guidance, and the integrity contract that keeps Workflow V2 current over time.
- Why a lower tier is not enough: the blast radius crosses repo policy, Codex app operating guidance, execution templates, and release-hygiene expectations for workflow changes.
- Owner: main Codex write lane
- Isolation expectation: keep one owner in the write lane on this long-lived review branch; record `single-thread fallback` for the accepted proof path in this run.
- Execution packet: `docs/execution/tasks/workflow-v2-phase-6/`

## Accepted Execution Brief

Verified:
- Audit the existing Phase 6 surfaces and keep the current direction where it already satisfies the goal.
- Tighten the workflow docs only where the loop is still underspecified in practice, especially around manual Codex app automation setup, anti-noise research-note discipline, and repeated-failure escalation.
- Add or update the smallest useful integrity checks so the Phase 6 contract is protected from drift.
- Close the slice with explicit dogfooding evidence and a concise Workflow V2 summary.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The accepted brief, success criteria, and proof path do not conflict.
- Risks, non-goals, and affected surfaces are explicit enough to build responsibly.
- Triggered architecture review, ADR state, and `T2` rollback or observability notes are explicit before broad implementation starts.

## Success Criteria

Rule:
- Each row should describe a concrete user-visible or maintainer-visible outcome, name the exact evidence that should prove it, and name at least one meaningful failure, bypass, or regression case the proof should catch.

| Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |
| --- | --- | --- | --- | --- |
| Research triggers and research-note discipline are explicit, short, and low-noise across the workflow contract. | Updated `docs/workflow-research-and-retro.md`, `docs/execution/templates/research-note.md`, and focused integrity assertions. | Research happens but maintainers still cannot tell when to create a note, what to update, or how to avoid duplicating the plan. | owner | `passed` |
| Workflow-retro discipline clearly turns repeated misses into the smallest reusable fix. | Updated retro docs, closeout templates, and integrity assertions. | Escaped defects or repeated reviewer findings are documented but never routed into AGENTS, templates, hooks, rules, or ADR follow-up. | owner | `passed` |
| The repo documents a practical manual Codex app automation path for recurring audits. | Updated `docs/automation-recipes.md`, `docs/codex-app-workflow.md`, and integrity assertions. | Maintainers still have prompt text but no clear setup path, environment choice, or output expectation. | owner | `passed` |
| Dogfooding covers trivial, normal multi-file, and high-risk architecture-sensitive task shapes with visible evidence. | Updated `docs/workflow-dogfooding.md`, one manual read-only audit result, and the existing enforcement and integrity test references. | The repo claims the workflow has been exercised, but the simulation path or results are missing or too vague to trust. | owner | `passed` |
| Focused tests prove the Phase 6 learning loop stays wired through the repo surfaces. | `python3 -m unittest tests.test_workflow_enforcement -v` and `python3 -m unittest tests.test_workflow_integrity -v` | Docs drift leaves research, retro, automation, or dogfooding guidance partially present but no longer coherent. | owner | `passed` |

## Constraints And Assumptions

Verified:
- The working tree already contains substantial draft Phase 6 material, so this slice should close gaps rather than reauthor the phase from scratch.
- Do not revert unrelated in-progress changes already present on this branch.
- Keep automations documented as manual-first and opt-in. Do not create checked-in live automation state.
- Use current official Codex docs for facts about automations, trusted repo config, and worktree behavior when wording depends on them.

Inferred:
- The biggest remaining risk is duplicate or slightly mismatched wording across workflow docs, not missing core concepts.
- ADR-0006 already captures the durable Phase 6 decision unless the slice uncovers a different automation or retro model.
- The current branch stays `codex/workflow-v2-review`, so the suggested clean branch name remains a recommendation rather than the live branch state.

## Non-Goals

- No live automation creation or checked-in automation schedules.
- No redesign of the earlier Workflow V2 phases, hook model, or install bridge.
- No new package-manager or installer behavior.
- No unrelated cleanup outside the Phase 6 workflow surfaces and their proof.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not a main concern in this slice | n/a | owner | `not-needed` |
| major architecture decision | the slice finalizes how the learning loop is documented and where repeated misses escalate | `docs/workflow-v2-design.md`, `docs/adr/ADR-0006-research-retro-and-automation-audits.md`, and repo workflow docs | owner | `done` |
| performance-sensitive work | not a main risk here | n/a | owner | `not-needed` |
| security-sensitive work | recurring automation guidance changes how maintainers think about read-only versus writing automation modes | official Codex automations and worktree docs plus local workflow docs | owner | `done` |
| migration or data-model change | no schema or data-model migration is planned in this slice | n/a | owner | `not-needed` |
| testing-strategy uncertainty | the main proof question is the smallest stable integrity coverage for Phase 6 expectations | `tests/test_workflow_integrity.py`, `tests/test_workflow_enforcement.py`, and repo docs | owner | `done` |
| UX, DX, or operator-surface choice | the slice is mostly about maintainer-facing workflow clarity and recurring audit setup | `docs/automation-recipes.md`, `docs/codex-app-workflow.md`, `README.md`, and local workflow docs | owner | `done` |
| Codex capability or tooling behavior | the docs rely on current behavior for trusted repo config, automations, and worktree-backed execution environments | official Codex best-practices, config, and worktree docs | owner | `done` |
| unknown or evolving domain | Codex app automation and helper behavior can evolve, so the current wording needs verification | official Codex docs plus repo docs | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: workflow-learning rules, recurring-audit setup guidance, retro escalation rules, and the docs-to-tests contract for keeping Workflow V2 current.
- Stable boundaries or invariants: keep one owner in the write lane; keep `research-note.md` optional; keep retro capture inside normal closeout artifacts instead of adding a new mandatory board; keep recurring audits manual-first and mostly read-only; keep `docs/execution/` and `docs/adr/` as the canonical shared memory surfaces.
- Rejected options worth recording: checked-in live automation schedules, mandatory research notes for every triggered task, a separate mandatory retro board, and automation guidance that assumes write-capable background work by default.
- Compatibility, migration, or control-surface constraints: the repo must still work without live automations; the docs must not promise a stable generated local-environment config filename that the official docs do not define; the top-level packet remains a compatibility mode while task packets stay the stronger long-term shape.

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this slice is part of the durable workflow contract for research, retro, and automation guidance.
- Path: `docs/adr/ADR-0006-research-retro-and-automation-audits.md`
- Status: `accepted (reuse unless a new durable decision appears)`
- Decision owner: workflow owner

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: workflow owner
- Rollback action: revert the Phase 6 doc and test changes together so the workflow contract and its proof stay aligned.
- Reversibility limits: the docs and tests need to roll back together, otherwise the repo may describe a learning loop that the integrity suite no longer expects, or the tests may enforce wording the docs no longer teach.
- Stop condition: hold completion if the docs, templates, and integrity tests disagree about when research notes are required, how retro escalation works, or how recurring audits should be set up.
- Observability signals to watch: `preflight.sh`, `audit-workflow.sh`, `tests.test_workflow_integrity`, any touched workflow docs, and the Phase 6 packet artifacts.
- Expected failure modes: research-note guidance becomes noisy or redundant; automation guidance drifts from current Codex app behavior; retro outputs lack a practical escalation path; dogfooding claims stop matching the real test coverage.

## Affected Surfaces

- `docs/workflow-research-and-retro.md`
- `docs/automation-recipes.md`
- `docs/workflow-dogfooding.md`
- `docs/execution/templates/research-note.md`
- `docs/codex-app-workflow.md`
- `README.md`
- `tests/test_workflow_integrity.py`
- `docs/execution/tasks/workflow-v2-phase-6/*`

## Milestones And Review Loops

1. [x] Refresh the Phase 6 packet, confirm the current Codex app facts, and pinpoint the remaining contract gaps.
2. [x] Tighten the Phase 6 docs so the research, retro, automation, and dogfooding path is explicit without adding noise.
3. [x] Add or update focused integrity checks and rerun the workflow proof.
4. [x] Refresh closeout artifacts with exact evidence, residual risks, and the final Workflow V2 summary.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: `planner`, `docs_researcher`, `qa_reviewer`, and `code_reviewer` in a fully helper-assisted run; this slice records `single-thread fallback` for the accepted proof path
- Useful slash commands: `/status`, `/diff`, `/review`, and `/resume`; in surfaces that expose it, `/debug-config` can help troubleshoot config precedence
- Suggested branch: `codex/workflow-v2-phase-6`
- Suggested worktree: `../worktrees/workflow-v2-phase-6`
- Handoff or resume note: use this packet as canonical continuity; the live branch is `codex/workflow-v2-review`, so treat the suggested branch as the clean-run target rather than the current branch state

## Validation Strategy

- Workflow gate commands:
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-6`
  - `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-6`
  - `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-6`
- Targeted automated proof:
  - `python3 -m unittest tests.test_workflow_integrity -v`
- Happy path:
  - the workflow docs give a practical, current path for research updates, recurring audits, and dogfooding, and the integrity suite agrees with that contract
- Edge or regression coverage:
  - research-note guidance stays optional and low-noise
  - recurring audits remain manual-first and mostly read-only
  - retro rules only escalate to AGENTS, templates, hooks, rules, or ADR work when failure patterns repeat
  - dogfooding still covers `T0`, `T1`, and `T2` scenarios with visible evidence

## Docs, Rollout, And Deferred Impact

- This slice will update maintainer-facing workflow docs and integrity tests because the repo's self-improvement contract is the product being changed.
- `release-rollout-note.md` should be refreshed because this is a `T2` workflow-contract slice.
- No `CHANGELOG.md` update is expected because this repo does not use one as the active release-history surface.
- If future Codex docs materially change automation setup or recurring-audit behavior, that should return as a narrow follow-up slice instead of being guessed here.

## Resume Guide

- Start with `docs/execution/tasks/workflow-v2-phase-6/working-memory.md` and this plan.
- Then inspect `docs/workflow-research-and-retro.md`, `docs/automation-recipes.md`, `docs/workflow-dogfooding.md`, `docs/codex-app-workflow.md`, `docs/execution/templates/research-note.md`, `README.md`, and `tests/test_workflow_integrity.py`.
- Current-source facts already verified for this slice: trusted projects can load repo-scoped `.codex/config.toml`, automations let maintainers choose the project, prompt, cadence, and execution environment, Git-repo automations can run in dedicated worktrees, and current Codex guidance still recommends stabilizing the method before scheduling repeated work.
