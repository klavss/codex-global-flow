# Test Report

Use this file after each meaningful validation run.

Record one row per command and one row per meaningful behavior scenario.

## Execution Context

- Task ID: `workflow-v2-phase-6`
- Execution packet: `docs/execution/tasks/workflow-v2-phase-6/`
- Branch or worktree: `codex/workflow-v2-review`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-6` | Prove the Phase 6 packet is structurally ready before shared edits continue. | `passed` |
| `python3 -m unittest tests.test_workflow_enforcement -v` | Prove the workflow guard and hook-facing checks still behave correctly after the Phase 6 tightening. | `passed` |
| `python3 -m unittest tests.test_workflow_integrity -v` | Prove the Phase 6 docs, templates, Codex workflow docs, and task-packet contract stay aligned. | `passed` |
| `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-6` | Confirm the active Phase 6 packet stayed current during closeout. | `passed` |
| `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-6` | Prove the final Phase 6 packet is ship-ready under the repo-owned gate. | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: research and retro docs, automation setup guidance, dogfooding guidance, Codex app workflow wording, one guard requirement for retro capture, and focused workflow tests
- Chosen test level: repo integration plus one manual read-only audit pass
- Why this level is enough: the main risk is contract drift between docs, templates, the guard, and the proof trail, so repo-level checks give more confidence than isolated unit tests alone
- Happy path covered: the Phase 6 packet is ready, the workflow suites pass, and the recurring-audit path is usable as a manual read-only workflow
- Edge, failure, or regression covered: review closeout now fails without `Steward follow-up required`, automation recipes keep the fields needed for manual scheduling, dogfooding evidence stays tied to live tests, and research-note guidance stays optional and low-noise

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| Research can stay in `plan.md` when it only confirms the current path | repo integrity | `WorkflowIntegrityTests.test_research_and_retro_docs_keep_research_notes_optional_and_short` | `passed` |
| Ship readiness now requires explicit retro follow-up capture | repo integration | `WorkflowEnforcementTests.test_ship_blocks_when_review_report_omits_steward_follow_up_field` | `passed` |
| Automation recipes still provide a usable manual setup shape | repo integrity | `WorkflowIntegrityTests.test_automation_recipes_stay_aligned_with_workflow_contract` | `passed` |
| Dogfooding docs still point at live workflow-enforcement evidence | repo integrity | `WorkflowIntegrityTests.test_workflow_dogfooding_references_live_enforcement_evidence` | `passed` |
| The `Weekly workflow health audit` recipe works as a manual read-only maintenance pass | manual audit | updated Phase 6 fixes recorded in `docs/workflow-dogfooding.md` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| Research triggers and research-note discipline are explicit, short, and low-noise across the workflow contract. | updated docs and `WorkflowIntegrityTests.test_research_and_retro_docs_keep_research_notes_optional_and_short` | `passed` | none |
| Workflow-retro discipline clearly turns repeated misses into the smallest reusable fix. | updated retro docs plus `WorkflowEnforcementTests.test_ship_blocks_when_review_report_omits_steward_follow_up_field` | `passed` | none |
| The repo documents a practical manual Codex app automation path for recurring audits. | updated `docs/automation-recipes.md`, `docs/codex-app-workflow.md`, and `WorkflowIntegrityTests.test_automation_recipes_stay_aligned_with_workflow_contract` | `passed` | none |
| Dogfooding covers trivial, normal multi-file, and high-risk architecture-sensitive task shapes with visible evidence. | updated `docs/workflow-dogfooding.md` plus `WorkflowIntegrityTests.test_workflow_dogfooding_references_live_enforcement_evidence` | `passed` | no real scheduled automation run yet |
| Focused tests prove the Phase 6 learning loop stays wired through the repo surfaces. | both workflow suites passed on `2026-04-04` | `passed` | none |

## Evidence

Verified:
- The Phase 6 packet passed `preflight` before the shared docs and tests changed.
- Both workflow suites passed after the Phase 6 doc, guard, and test updates.
- A manual read-only run of the `Weekly workflow health audit` recipe produced actionable issues that were fixed in the same slice: automation setup clarity, research-note anti-noise wording, retro-field enforcement, and dogfooding evidence liveness.

## Rollback And Observability Checks

Verified:
- The rollback story stays coherent because the docs, guard requirement, and tests were tightened together.
- The main observability signals for this slice are `preflight.sh`, `audit-workflow.sh`, `ship-check.sh`, `tests.test_workflow_enforcement`, `tests.test_workflow_integrity`, and the Phase 6 packet itself.

## Coverage Gaps And Follow-Ups

Pending:
- The repo still does not have a live scheduled automation run recorded in tracked evidence; the current proof is one manual read-only audit plus the workflow suites.
- Research-trigger explicitness is still stronger in policy and templates than in guard-level row-by-row enforcement.
