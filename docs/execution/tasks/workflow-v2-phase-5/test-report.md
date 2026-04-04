# Test Report

Use this file after each meaningful validation run.

Record one row per command and one row per meaningful behavior scenario.

## Execution Context

- Task ID: `workflow-v2-phase-5`
- Execution packet: `docs/execution/tasks/workflow-v2-phase-5/`
- Branch or worktree: `codex/workflow-v2-review`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-5` | Prove the T2 packet is structurally ready before implementation continues. | `passed` |
| `python3 -m py_compile scripts/workflow/workflow_guard.py scripts/workflow/codex_hook.py` | Catch syntax errors in the shared guard and hook entry point. | `passed` |
| `python3 -m unittest tests.test_workflow_enforcement -v` | Prove the rule engine, tier severity, and hook denial messages behave as expected. | `passed` |
| `python3 -m unittest tests.test_workflow_integrity -v` | Prove the docs, config, hooks, and workflow surfaces still align after the Phase 5 hardening. | `passed` |
| `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-5` | Confirm the active packet is current before final ship. | `passed` |
| `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-5` | Prove the final Phase 5 packet is ship-ready under the repo-owned gate. | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: shared workflow enforcement logic, hook denial messages, maintainer-facing workflow docs, ADR-0005, and focused enforcement tests
- Chosen test level: repo integration plus focused Python unit coverage
- Why this level is enough: the main risk is contract drift between the guard, the hook path, and the docs, so repo-level script and test coverage gives better confidence than isolated pure-function tests alone
- Happy path covered: `T2` packets pass preflight, the guard compiles, focused enforcement tests pass, and integrity checks still agree with the documented workflow
- Edge, failure, or regression covered: `T0` stays light, `T1` warns on maintainer-facing release hygiene, `T2` blocks on missing proof or ADR discipline, and hook denials point to the matching fallback command and first blocking artifact

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| Missing plan artifacts fail before broad implementation for non-trivial work | repo integration | `test_preflight_fails_when_required_plan_artifacts_are_missing` plus `preflight.sh --task-id workflow-v2-phase-5` | `passed` |
| Missing architecture or resume sections still fail structural preflight | repo integration | `test_preflight_fails_when_plan_is_missing_architecture_trigger_section` and `test_preflight_fails_when_plan_is_missing_resume_sections` | `passed` |
| `T1` behavior-sensitive changes warn instead of blocking at commit | repo integration | `test_commit_warns_for_t1_behavior_change_without_test_report` | `passed` |
| `T1` maintainer-facing workflow changes warn on missing release hygiene at ship | repo integration | `test_ship_warns_for_t1_workflow_change_without_release_note` | `passed` |
| `T2` control-surface changes block without a ready ADR | repo integration | `test_commit_blocks_for_t2_control_surface_change_without_adr` | `passed` |
| Hook-denied `git commit` and `git push` messages point to the exact fallback command and blocking artifact | repo integration | `test_commit_hook_denial_points_to_fallback_command_and_artifact` and `test_ship_hook_denial_points_to_fallback_command_and_artifact` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| The repo has one clear progressive-enforcement design that explains hooks, fallback scripts, waivers, and tier-based strictness. | `tests.test_workflow_integrity -v`, updated docs, and ADR-0005 hardening | `passed` | none |
| The fallback command suite blocks or warns for the required Phase 5 cases with actionable messages. | `tests.test_workflow_enforcement -v`, `py_compile`, and guard or hook patches | `passed` | none |
| The hook path is helpful where supported, but the system still works when hooks are unavailable or limited. | Hook denial tests plus docs that keep the fallback scripts authoritative | `passed` | none |
| Tier behavior stays proportionate across `T0`, `T1`, and `T2`. | Focused enforcement tests for `T0`, `T1`, and `T2` outcomes | `passed` | none |
| Tests prove the enforcement layer and docs stay aligned as the rules evolve. | `tests.test_workflow_enforcement -v` and `tests.test_workflow_integrity -v` | `passed` | no live Codex-app hook smoke test yet |

## Evidence

Verified:
- The shared guard and hook entry point compile cleanly.
- The enforcement suite now covers the new `T1` release-hygiene warning and the more actionable hook denial path.
- The integrity suite still agrees that the docs, config, and hook surfaces describe the same workflow contract.

## Rollback And Observability Checks

Verified:
- The rollback story stays coherent because the guard logic, hook messaging, docs, ADR, and tests were updated together.
- The main observability signals for this slice are still the repo-owned commands: `preflight.sh`, `audit-workflow.sh`, `commit-check.sh`, `ship-check.sh`, and the focused test suite output.

## Coverage Gaps And Follow-Ups

Pending:
- The repo still does not have a live Codex-app harness for end-to-end hook execution, so hook behavior is proven through direct script invocation rather than a full in-app run.
