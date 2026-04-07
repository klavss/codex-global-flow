# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

## Objective

Verified:
- Make clean-slate review materially stronger in the repo-first workflow without reintroducing old workflow sprawl.

## Tier And Entry Check

- Task ID: `clean-slate-gate`
- Selected tier: `T2`
- Why this tier: this changes a live workflow contract, task-packet expectations, and guard enforcement.
- Why a lower tier is not enough: a weak or ambiguous challenge gate affects future workflow quality across the repo kit.
- Owner: main Codex write lane
- Isolation expectation: one writer, with `single-thread fallback` recorded for this run
- Execution packet: `docs/execution/tasks/clean-slate-gate/`

## Accepted Execution Brief

Verified:
- Tighten the clean-slate challenge so the repo-first workflow makes it explicit, reviewable, and harder to skip for `T1` and `T2`.
- Keep the change lean: strengthen policy wording, add packet evidence fields, add a narrow `T2` preflight check, and cover it with tests.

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
| `AGENTS.md`, `docs/workflow.md`, and the BotBrigade skills say clearly that `T1` and `T2` require a clean-slate challenge when helper lanes are available and that same-thread self-critique does not satisfy the gate. | doc diff plus repo tests | wording stays soft enough that same-thread review still looks equivalent to clean-slate review | owner | `passed` |
| The task-packet templates require explicit clean-slate challenge fields so future plans have to record whether the gate passed or was waived. | template diff plus `preflight` behavior | a `T2` task still looks ready without saying whether clean-slate review happened | owner | `passed` |
| `preflight` blocks a `T2` packet when the clean-slate challenge outcome is missing or still pending, but allows an explicit waiver path. | `tests/test_workflow_guard.py` plus `./scripts/workflow/preflight.sh --task-id clean-slate-gate` | `T2` work can still start broad implementation without challenge evidence or waiver detail | owner | `passed` |
| The change stays lean and repo-first: no new docs set, no new helper role, and no compatibility fallback path. | diff review plus repo contract tests | the fix adds new workflow sprawl or restores removed surfaces | owner | `passed` |

## Constraints And Assumptions

Verified:
- Keep the repo-first workflow lean.
- Do not reintroduce hook-first behavior, duplicate docs, or a second packet path.

Inferred:
- The current soft wording is the main reason the clean-slate gate feels weak, not a missing helper role.
- A `T2` preflight requirement is enough leverage for now; `T1` can stay doc-enforced unless evidence says that is too soft.

## Non-Goals

- Do not add new helper roles or new workflow docs.
- Do not require isolated review for `T0`.
- Do not turn `preflight` into a broad ship-level policy linter.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not in scope | none | owner | `not-needed` |
| major architecture decision | the clean-slate gate is part of the workflow contract | local repo docs and ADRs | owner | `local-only` |
| performance-sensitive work | not in scope | none | owner | `not-needed` |
| security-sensitive work | not in scope | none | owner | `not-needed` |
| migration or data-model change | not in scope | none | owner | `not-needed` |
| testing-strategy uncertainty | the guard needs narrow but real proof | local guard tests | owner | `local-only` |
| UX, DX, or operator-surface choice | this changes operator expectations in the packet and docs | local docs | owner | `local-only` |
| Codex capability or tooling behavior | the rule depends on helper-lane availability and same-thread fallback behavior already modeled by the repo | local repo contract | owner | `local-only` |
| unknown or evolving domain | not in scope | none | owner | `not-needed` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: workflow-contract and guard-behavior change
- Stable boundaries or invariants: one write lane, repo-first workflow, task packets as the only shared memory
- Rejected options worth recording: add new docs, add a new helper lane, or restore hook-level enforcement
- Compatibility, migration, or control-surface constraints: existing lean workflow surfaces stay canonical

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this changes the live workflow contract around planning and challenge gates
- Path: `docs/adr/ADR-0002-clean-slate-challenge-gate.md`
- Status: `accepted`
- Decision owner: owner

## Clean-Slate Challenge Gate

- Clean-slate review required: yes
- Why: this task changes the workflow contract itself and should not rely on same-thread intuition alone
- Clean-slate reviewer lane: `single-thread fallback` for this run
- Clean-slate status: `waived`
- Clean-slate evidence: keep the explicit waiver and final review note; tighten the workflow so future `T2` tasks must record this state in the plan
- Clean-slate waiver ID: `WF-SINGLE-THREAD`
- Clean-slate residual risk: reduced review independence for this task's design judgment

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: owner
- Rollback action: revert this slice to restore the softer clean-slate wording and previous guard behavior
- Reversibility limits: future packets created after the template change would keep the new fields, but the workflow remains reversible through Git
- Stop condition: hold if the new rule starts blocking honest `T2` packets that clearly recorded a clean-slate pass or waiver
- Observability signals to watch: `preflight` failures, test regressions, and whether the packet language stays understandable
- Expected failure modes: over-strict enforcement, vague template wording, or duplicated clean-slate fields that add noise instead of pressure

## Affected Surfaces

- `AGENTS.md`
- `docs/workflow.md`
- `docs/task-packets.md`
- `.agents/skills/botbrigade/SKILL.md`
- `.agents/skills/botbrigade-plan/SKILL.md`
- `.agents/skills/botbrigade-review/SKILL.md`
- `docs/execution/templates/plan.md`
- `docs/execution/templates/working-memory.md`
- `scripts/workflow/workflow_guard.py`
- `tests/test_workflow_guard.py`
- `tests/test_repo_contract.py`
- `docs/adr/ADR-0002-clean-slate-challenge-gate.md`

## Milestones And Review Loops

1. [x] Refresh the packet and ADR so the accepted rule is explicit.
2. [x] Tighten docs and templates around clean-slate evidence.
3. [x] Add the narrow `T2` preflight check and update tests.
4. [x] Run gates and finalize review evidence.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane: main thread
- Recommended repo `.codex` helpers: `clean_slate_reviewer`, `code_reviewer`, `qa_reviewer`
- Useful slash commands: none
- Suggested branch: `codex/clean-slate-gate`
- Suggested worktree: `../worktrees/clean-slate-gate`
- Handoff or resume note: keep the change narrow; do not solve more than clean-slate gate clarity and enforcement

## Validation Strategy

- `./scripts/workflow/preflight.sh --task-id clean-slate-gate`
- `./scripts/workflow/ship-check.sh --task-id clean-slate-gate`
- `./scripts/workflow/run-repo-tests.sh`
- Happy path: a ready `T2` packet with explicit clean-slate evidence passes `preflight`.
- Edge case: a `T2` packet with missing or pending clean-slate status fails `preflight`.
- Regression check: the repo contract still reflects the lean Workflow V1 surface.

## Docs, Rollout, And Deferred Impact

- Update repo policy, workflow docs, the main BotBrigade skill, packet templates, ADRs, and the active release-rollout note for this task.

## Resume Guide

- The goal is to harden clean-slate review in the lean repo-first workflow.
- Keep the solution small: docs, template fields, one ADR, one narrow `T2` preflight check, and tests.
- Preserve the recorded `WF-SINGLE-THREAD` waiver for this run; the task is about future workflow quality, not pretending this run had full isolation.
