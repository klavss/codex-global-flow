# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

## Objective

Verified:
- Implement Phase 5 of Workflow V2 by turning the workflow rules into proportionate, reviewable enforcement with a first-class hook path, deterministic fallback scripts, explicit waivers, and clear fix-forward messages.

## Tier And Entry Check

- Task ID: `workflow-v2-phase-5`
- Selected tier: `T2`
- Why this tier: the slice changes workflow enforcement rules, hook behavior, fallback validation commands, test expectations, and maintainer-facing workflow contracts.
- Why a lower tier is not enough: the blast radius crosses repo policy, implementation flow, commit and ship gates, ADR discipline, and release-hygiene expectations.
- Owner: main Codex write lane
- Isolation expectation: keep one owner in the write lane; record `single-thread fallback` because helper-agent delegation is not available in this run without explicit user authorization.
- Execution packet: `docs/execution/tasks/workflow-v2-phase-5/`

## Accepted Execution Brief

Verified:
- Audit the current enforcement surfaces and keep the existing shared-guard design where it already fits the repo goals.
- Tighten the enforcement rules so they cover the required Phase 5 cases without turning hooks into the only workflow contract.
- Keep `T0` light, make `T1` moderately strict, and make `T2` clearly blocking where the next slice or ship decision would otherwise be unsafe.
- Improve docs and test coverage so maintainers can tell what is enforced, what is advisory, which command to run, and how to record a waiver.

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
| The repo has one clear progressive-enforcement design that explains hooks, fallback scripts, waivers, and tier-based strictness. | Updated [`docs/workflow-enforcement.md`](/Users/klavss/codex-global-flow/docs/workflow-enforcement.md), [`docs/codex-app-workflow.md`](/Users/klavss/codex-global-flow/docs/codex-app-workflow.md), and ADR-0005. | Maintainers still cannot tell when hooks help, when scripts are authoritative, or what bypass path is legitimate. | owner | `passed` |
| The fallback command suite blocks or warns for the required Phase 5 cases with actionable messages. | Updated [`scripts/workflow/workflow_guard.py`](/Users/klavss/codex-global-flow/scripts/workflow/workflow_guard.py), wrapper scripts, and focused enforcement tests. | Missing plan artifacts, stale packets, missing test evidence, missing ADRs, or incomplete release hygiene still slip through without a precise next step. | owner | `passed` |
| The hook path is helpful where supported, but the system still works when hooks are unavailable or limited. | Updated [`scripts/workflow/codex_hook.py`](/Users/klavss/codex-global-flow/scripts/workflow/codex_hook.py), [`.codex/hooks.json`](/Users/klavss/codex-global-flow/.codex/hooks.json), [`.codex/config.toml`](/Users/klavss/codex-global-flow/.codex/config.toml), and docs. | The repo silently depends on hooks, or hook checks become misleading in environments that only support part of the flow. | owner | `passed` |
| Tier behavior stays proportionate: `T0` is lightweight, `T1` uses mixed warn and block behavior, and `T2` blocks where higher risk makes drift unsafe. | Guard logic plus tests that exercise `T0`, `T1`, and `T2` outcomes. | The workflow becomes noisy for trivial work or too weak for high-blast-radius changes. | owner | `passed` |
| Tests prove the enforcement layer and docs stay aligned as the rules evolve. | `python3 -m unittest tests.test_workflow_enforcement -v`, `python3 -m unittest tests.test_workflow_integrity -v`, and final workflow gate output. | Future edits change rule behavior or docs wording without updating the expected outcomes. | owner | `passed` |

## Constraints And Assumptions

Verified:
- Hooks may be experimental, missing, or partial in some environments.
- The repo must not rely on hooks as the only control path.
- Error messages should tell the maintainer exactly what to fix and where.
- Avoid noisy blockers that would make `T0` or light `T1` work frustrating.
- Do not revert unrelated in-progress changes already present on this branch.

Inferred:
- The current branch already contains a first-pass Phase 5 implementation, so this slice is a hardening pass that should close concrete gaps instead of redesigning the whole system.
- ADR-0005 is already the right durable decision record unless the design shifts materially.
- The current branch remains `codex/workflow-v2-review` because this work is continuing inside a long-lived in-progress review branch; the recommended clean branch name for a fresh run would still be `codex/workflow-v2-phase-5`.

## Non-Goals

- No attempt to make hooks fully portable across environments that the official Codex docs still describe as unsupported or experimental.
- No CI-only redesign of workflow enforcement.
- No expansion into unrelated installer, package-manager, or automation features unless the Phase 5 checks directly require a small doc or test touch.
- No hidden cleanup unrelated to workflow enforcement.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not the main risk in this slice | n/a | owner | `not-needed` |
| major architecture decision | the slice finalizes how hook-backed enforcement and fallback scripts divide responsibility | `docs/workflow-v2-design.md`, `docs/adr/ADR-0005-progressive-enforcement-hooks-and-fallbacks.md`, and local workflow docs | owner | `done` |
| performance-sensitive work | not a main concern here | n/a | owner | `not-needed` |
| security-sensitive work | hook gating and ship checks affect when risky commands are denied or allowed | official Codex hook and config docs plus local workflow docs | owner | `done` |
| migration or data-model change | the slice changes how maintainers move from advisory workflow prose to enforceable commands | local workflow docs, ADR-0005, and the guard scripts | owner | `done` |
| testing-strategy uncertainty | the slice needs the smallest useful behavior tests for stage and tier outcomes | `tests/test_workflow_enforcement.py` and the guard implementation | owner | `done` |
| UX, DX, or operator-surface choice | the main outcome is a maintainable developer experience for planning, commit, and ship checks | `docs/workflow-enforcement.md`, `docs/codex-app-workflow.md`, and script help text | owner | `done` |
| Codex capability or tooling behavior | the hook path depends on current Codex config and hook behavior | official Codex config and hook docs | owner | `done` |
| unknown or evolving domain | Codex hooks are still evolving and environment support can vary | official Codex docs | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: repo-level enforcement design, hook-versus-fallback responsibilities, waiver semantics, tier-based blocking behavior, and release-hygiene gating.
- Stable boundaries or invariants: fallback scripts remain authoritative; hooks stay additive; waivers stay explicit and reviewable; `T0` stays light; the shared guard remains the single source of enforcement logic where practical.
- Rejected options worth recording: hook-only enforcement, CI-only enforcement, and low-signal blockers that punish docs-only or trivial work.
- Compatibility, migration, or control-surface constraints: hooks may be unavailable or partial; the repo must support both top-level packets and task packets; staged and unstaged change detection must stay predictable; failure messages must point to exact files and commands.

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this slice changes the durable workflow contract for enforcement, waivers, and fallback behavior.
- Path: `docs/adr/ADR-0005-progressive-enforcement-hooks-and-fallbacks.md`
- Status: `update-if-needed`
- Decision owner: workflow owner

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: workflow owner
- Rollback action: revert the Phase 5 guard, tests, hook guidance, and docs together so the workflow contract stays internally consistent.
- Reversibility limits: the guard logic, docs, wrapper scripts, and tests need to roll back together, otherwise the repo will document enforcement that the scripts do not actually perform.
- Stop condition: hold completion if the guard behavior, tests, and docs disagree about when a rule is advisory versus blocking.
- Observability signals to watch: `preflight`, `audit-workflow`, `commit-check`, `ship-check`, focused enforcement tests, and the hook denial messages produced by `codex_hook.py`.
- Expected failure modes: stale template packets pass when they should fail; `T1` and `T2` warnings or errors are misclassified; hooks deny the wrong command; fallback scripts and docs drift apart; waiver parsing becomes too loose or too strict.

## Affected Surfaces

- `.codex/config.toml`
- `.codex/hooks.json`
- `AGENTS.md`
- `docs/codex-app-workflow.md`
- `docs/workflow-enforcement.md`
- `docs/workflow-v2-design.md`
- `docs/adr/ADR-0005-progressive-enforcement-hooks-and-fallbacks.md`
- `scripts/workflow/preflight.sh`
- `scripts/workflow/audit-workflow.sh`
- `scripts/workflow/commit-check.sh`
- `scripts/workflow/ship-check.sh`
- `scripts/workflow/codex_hook.py`
- `scripts/workflow/workflow_guard.py`
- `tests/test_workflow_enforcement.py`
- `tests/test_workflow_integrity.py`

## Milestones And Review Loops

1. [x] Refresh the Phase 5 packet, confirm the current Codex hook/config behavior, and identify concrete enforcement gaps.
2. [x] Tighten the guard logic, hook behavior, and wrapper-script story so the required rules are covered with proportionate severity.
3. [x] Update docs and ADR wording so maintainers can tell what is enforced, what is advisory, and how to fix or waive failures.
4. [x] Run workflow checks and targeted tests, then refresh closeout artifacts with exact evidence and residual risks.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: `planner`, `clean_slate_reviewer`, `architecture_reviewer`, `qa_reviewer`, `code_reviewer`, `docs_researcher`, and `context_keeper` in a normal run; this slice records `single-thread fallback`
- Useful slash commands: `/status`, `/debug-config`, `/diff`, `/review`, `/compact`, and `/resume`
- Suggested branch: `codex/workflow-v2-phase-5`
- Suggested worktree: `../worktrees/workflow-v2-phase-5`
- Handoff or resume note: use this packet as canonical continuity; the actual current branch is `codex/workflow-v2-review`, so treat the suggested branch as the clean-run target rather than the current branch state

## Validation Strategy

- Workflow gate commands:
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-5`
  - `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-5`
  - `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-5`
  - `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-5`
- Targeted automated proof:
  - `python3 -m unittest tests.test_workflow_enforcement -v`
  - `python3 -m unittest tests.test_workflow_integrity -v`
- Happy path:
  - required planning artifacts fail fast for non-trivial work, commit and ship checks classify issues by tier, and the docs explain how to use hooks and fallback commands together
- Edge or regression coverage:
  - `T0` stays lightweight
  - `T1` warns where the repo wants a fix but not a hard stop
  - `T2` blocks on stale or missing proof where the next slice or ship decision would be unsafe
  - tracked waivers suppress the matching rule without hiding unrelated findings
  - hook messages stay specific when denying `git commit`, `git push`, `git merge`, or `gh pr create`

## Docs, Rollout, And Deferred Impact

- This slice will update maintainer-facing docs, ADR-0005, and enforcement tests because the repo's workflow contract changes.
- No `CHANGELOG.md` update is expected because this repo does not use one as the active release-history surface.
- If future Codex docs broaden hook support or add new hook guarantees, that should come back as a later slice instead of being guessed here.

## Resume Guide

- Start with `docs/execution/tasks/workflow-v2-phase-5/working-memory.md` and this plan.
- Then inspect `docs/workflow-enforcement.md`, `docs/codex-app-workflow.md`, `.codex/config.toml`, `.codex/hooks.json`, `scripts/workflow/workflow_guard.py`, `scripts/workflow/codex_hook.py`, `tests/test_workflow_enforcement.py`, and `docs/adr/ADR-0005-progressive-enforcement-hooks-and-fallbacks.md`.
- Current-source facts already verified for this slice: project-scoped `.codex/config.toml` files are supported in trusted repos, current builds still describe hooks as experimental, repo and home hooks can both run, and current command-matcher hook behavior is limited enough that fallback scripts must stay authoritative.
