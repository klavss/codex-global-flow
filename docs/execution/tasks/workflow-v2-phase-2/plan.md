# Plan

## Objective

Verified:
- Implement Phase 2 of Workflow V2 by making task tiers, gate pass or fail rules, architecture ownership, drift and reopen logic, ADR discipline, and T2 rollback or observability expectations explicit, coherent, and enforceable across the repo workflow surfaces.

## Tier And Entry Check

- Task ID: `workflow-v2-phase-2`
- Selected tier: `T2`
- Why this tier: the slice changes the workflow contract, role boundaries, execution templates, enforcement expectations, ADR discipline, and maintainer-facing docs
- Why a lower tier is not enough: this is the repo’s own workflow logic, so ambiguity here multiplies into later tasks instead of staying local
- Owner: main Codex write lane
- Isolation expectation: one owner in the write lane with required read-only clean-slate, architecture, QA, and docs-research helpers before final design edits
- Execution packet: `docs/execution/tasks/workflow-v2-phase-2/`

## Accepted Execution Brief

Verified:
- Keep BotBrigade’s one-owner write lane and lightweight `T0` behavior.
- Make `T1` and `T2` materially stricter by tightening the gate rules, template contracts, and top-level workflow summaries rather than inventing a separate workflow path.
- Turn soft guidance into explicit “what must be true” rules before broad implementation starts, before another slice continues, and before merge or closeout.
- Update the workflow docs and templates together with the smallest useful test and guard changes so the stricter contract is provable instead of aspirational.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The accepted brief, gate changes, template changes, and proof path do not conflict.
- The Phase 2 scope is explicit enough to update docs, templates, ADRs, and workflow checks without reopening broader repo redesign.
- The pre-implementation contract, milestone continuation contract, and merge or completion contract are all concrete enough to prove with doc checks or tests.

## Success Criteria

Rule:
- Each row must describe a concrete user-visible or maintainer-visible outcome, name the exact evidence that will prove it, and name at least one meaningful failure, regression, or bypass case the proof should catch.

| Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |
| --- | --- | --- | --- | --- |
| The workflow uses one explicit tier model with clear `T0`, `T1`, and `T2` triggers and no ADR ambiguity. | Updated tier docs across `AGENTS.md`, `README.md`, `operating-modes.md`, `workflow-v2-design.md`, and ADR-0002 plus integrity tests for required wording. | A `T2` workflow-contract change could still be described as ADR-optional or treated like lightweight `T1` work. | owner | `ready` |
| The workflow defines explicit in-flight and post-task role ownership for `Lead`, `Architecture Reviewer`, and `Workflow Steward`. | Updated design, role rules, contracts, and codex-app workflow docs. | Architecture review could silently become a second owner lane, or workflow steward could drift into the live critical path. | owner | `ready` |
| The gate model now states what must be true before implementation starts, before a slice continues, and before final ship or merge. | Updated gate docs, templates, and workflow summaries plus workflow-enforcement or integrity tests for the new required sections. | A slice could continue without traceable evidence, without a drift rationale, or without a recorded reopen decision. | owner | `ready` |
| ADR, rollback, reversibility, and observability discipline for `T2` are explicit enough to guide both humans and workflow checks. | Updated plan or ADR templates, updated ADR-0002 wording, updated enforcement docs, and targeted enforcement tests where needed. | A `T2` task could pass with a vague “rollback by revert” note and no owner, stop condition, or signals. | owner | `ready` |
| Current-source Codex claims around hooks, local environments, subagents, and AGENTS discovery are accurate. | Updated wording in enforcement and app-workflow docs plus the tracked research note citing official docs checked on `2026-04-04`. | The repo could overstate hook maturity, understate Bash-only matcher limits, or describe helper lanes as automatic background behavior. | owner | `ready` |

## Constraints And Assumptions

Verified:
- Keep the slice focused on workflow logic, docs, templates, and the smallest useful enforcement or test changes.
- Preserve one-owner write-lane discipline.
- Do not make `T0` feel like a documentation-heavy path.
- Update only the workflow surfaces that materially contribute to the tier, gate, role, ADR, and proof story.

Inferred:
- The repo already has the right overall Workflow V2 direction, so the highest-value work is making the existing model more operational and less ambiguous.
- Updating ADR-0002 is enough for the durable Phase 2 decision record unless implementation exposes a second independent decision family.

## Non-Goals

- No new installer redesign beyond wording or contract adjustments needed for Phase 2 coherence.
- No new automation schedules.
- No new multi-writer workflow or second write lane.
- No attempt to redesign the entire repo structure or replace the existing execution-packet model.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not applicable | none | owner | `n/a` |
| major architecture decision | this slice changes workflow boundaries, role ownership, gate semantics, and ADR discipline | local workflow docs plus ADR-0002 and BotBrigade references | owner | `done` |
| performance-sensitive work | not applicable | none | owner | `n/a` |
| security-sensitive work | hook and guard wording touches enforcement behavior, but not a new security model | official Codex hooks docs plus local enforcement docs | owner | `done` |
| migration or data-model change | the workflow contract and packet templates are a maintainer-facing migration surface | `AGENTS.md`, `README.md`, templates, ADRs, and release notes | owner | `done` |
| testing-strategy uncertainty | the repo needs the smallest useful tests for stronger gate or template discipline | `tests/test_workflow_integrity.py`, `tests/test_workflow_enforcement.py`, and `workflow_guard.py` | owner | `done` |
| UX, DX, or operator-surface choice | the workflow should explain explicit subagent use, hook limits, and top-level “what must be true” summaries clearly | official Codex docs, `docs/codex-app-workflow.md`, `README.md`, and `AGENTS.md` | owner | `done` |
| Codex capability or tooling behavior | hook behavior, AGENTS layering, local-environment setup, and explicit subagent usage are part of the workflow contract in this slice | official Codex docs on hooks, customization, local environments, and best practices | owner | `done` |
| unknown or evolving domain | Codex hooks, AGENTS discovery, and local-environment guidance are evolving enough to verify | official Codex docs on hooks, local environments, customization, and best practices | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: workflow gate semantics, role-boundary changes, ADR discipline, merge or completion rules, and new `T2` rollback or observability expectations
- Stable boundaries or invariants: keep one owner in the write lane, keep architecture review read-only, keep workflow steward post-task only, and keep `T0` lightweight
- Rejected options worth recording: separate workflow paths by tier, automatic helper lanes, and a second in-flight owner for architecture or workflow governance
- Compatibility, migration, or control-surface constraints: preserve existing task-packet and compatibility-bridge paths while making the stricter `T1` and `T2` contract explicit

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this slice changes the workflow contract, gate discipline, role boundaries, and ADR or rollback expectations
- Path: `docs/adr/ADR-0002-tiered-workflow-gates-and-governance.md`
- Status: update existing ADR
- Decision owner: workflow owner for rollout and follow-up

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: main Codex write lane until handoff or merge.
- Rollback action: revert the Phase 2 workflow-contract patch across docs, templates, workflow guard expectations, tests, and ADR-0002 together.
- Reversibility limits: the patch is easy to revert in Git, but partial rollback would be risky because docs, templates, and enforcement would drift apart immediately.
- Stop condition: hold the slice if the stricter workflow creates contradictory rules across docs and checks, or if the updated contract clearly makes `T0` heavier without adding confidence.
- Observability signals to watch: `preflight`, `commit-check`, `ship-check`, targeted workflow tests, and any integrity-test failures about missing required sections or stale wording.
- Expected failure modes: stale template placeholders, top-level docs drifting from gate docs, review templates that still allow evidence gaps, or enforcement wording overstating hook capability.

## Affected Surfaces

- `.agents/skills/botbrigade/SKILL.md`
- `.agents/skills/botbrigade/references/gates.md`
- `.agents/skills/botbrigade/references/role-rules.md`
- `.agents/skills/botbrigade/references/contracts.md`
- `.agents/skills/botbrigade/references/operating-modes.md`
- `.agents/skills/botbrigade/references/codex-stack.md`
- `AGENTS.md`
- `README.md`
- `docs/workflow-v2-design.md`
- `docs/workflow-enforcement.md`
- `docs/codex-app-workflow.md`
- `docs/execution/README.md`
- `docs/execution/tasks/README.md`
- `docs/execution/templates/working-memory.md`
- `docs/execution/templates/plan.md`
- `docs/execution/templates/review-report.md`
- `docs/execution/templates/test-report.md`
- `docs/adr/ADR-template.md`
- `docs/adr/ADR-0002-tiered-workflow-gates-and-governance.md`
- `scripts/workflow/workflow_guard.py`
- `tests/test_workflow_integrity.py`
- `tests/test_workflow_enforcement.py`

## Milestones And Review Loops

1. [x] Refresh the Phase 2 packet, ADR path, and research note so preflight is honest before broad edits.
2. [x] Update the workflow design, BotBrigade role or gate docs, and top-level summaries so tier, role, gate, and reopen rules say the same thing.
3. [x] Tighten the execution templates and ADR template so proof, architecture triggers, drift rationale, and steward handoff are operational instead of implied.
4. [x] Update the workflow guard expectations or tests only where the stricter contract needs a real check.
5. [x] Run targeted workflow checks and tests, refresh review or rollout artifacts, and call out breaking changes explicitly.

Continuation rule for each meaningful slice:
- Do not continue to the next slice until the current slice has an updated packet, a recorded drift class with rationale, updated proof notes, and a review decision that says it is safe to build on or explains the reopen.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: `clean_slate_reviewer`, `architecture_reviewer`, `qa_reviewer`, and `docs_researcher` already used for the design gate
- Useful slash commands: `/status`, `/diff`, `/review`
- Suggested branch: `codex/workflow-v2-phase-2`
- Suggested worktree: `../worktrees/workflow-v2-phase-2`
- Handoff or resume note: start with this plan, then read the research note and ADR-0002 before touching workflow docs

## Validation Strategy

- Workflow guard commands:
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-2`
  - `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-2`
  - `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-2`
- Targeted suites:
  - `python3 -m unittest tests.test_workflow_integrity -v`
  - `python3 -m unittest tests.test_workflow_enforcement -v`
- Happy-path proof:
  - the repo docs, templates, and guard agree on tiers, gates, roles, ADR discipline, and T2 rollback or observability rules
- Edge or regression proof:
  - the guard or tests catch missing Phase 2-required template sections or stale gate wording instead of silently accepting them

## Docs, Rollout, And Deferred Impact

- This slice must update docs and templates because it changes how future non-trivial tasks are planned, reviewed, and closed.
- `release-rollout-note.md` is likely needed because this is maintainer-facing workflow behavior.
- No `CHANGELOG.md` update is expected unless the repo chooses to treat workflow docs as its release-history surface for this slice.
- Any follow-up that is genuinely deferred should move to backlog instead of being hidden in the final summary.

## Resume Guide

- Start with this plan and the Phase 2 research note.
- Then compare the current workflow surfaces against the helper findings:
  - clean-slate gaps: stronger gate pass or fail rules, template traceability, steward handoff
  - architecture gaps: explicit architecture triggers, ADR strictness, rollback owner or stop condition details
  - QA gaps: milestone continuation contract, drift rationale, acceptance-trace review
  - docs gaps: explicit subagent wording, hook behavior limits, layered AGENTS discovery
- Update ADR-0002 only if the implementation still fits the same decision family; otherwise stop and reopen the plan.
