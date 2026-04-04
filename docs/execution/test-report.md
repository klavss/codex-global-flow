# Test Report

## Execution Context

- Task ID: `workflow-v2-phase-1-artifacts`
- Execution packet: top-level `docs/execution/*.md` compatibility local-mode mirror of the current Phase 1 slice
- Branch or worktree: `codex/workflow-v2-review`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/preflight.sh --task-id workflow-v2-review` | Verify the active branch task packet is ready before broad implementation and still passes after the Phase 1 patch. | `passed` |
| `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-review` | Verify the branch packet is structurally complete, including the tracked research note. | `passed` |
| `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-review` | Verify the refreshed active packet and working tree pass the advisory workflow audit. | `passed` |
| `./scripts/workflow/commit-check.sh --task-id workflow-v2-review` | Verify the branch packet passes the non-trivial commit gate. | `passed` |
| `./scripts/workflow/ship-check.sh --task-id workflow-v2-review` | Verify the branch packet passes the final non-trivial ship gate. | `passed` |
| `python3 -m unittest tests.test_workflow_integrity -v` | Recheck repo docs, templates, worktree bootstrap, and workflow-surface consistency. | `passed` |
| `python3 -m unittest tests.test_workflow_enforcement -v` | Recheck guard behavior after the stronger packet-readiness checks. | `passed` |
| `python3 -m unittest tests.test_package_manager -v` | Verify the shipped install contract still matches the updated repo guidance. | `passed` |
| `python3 -m unittest discover -s tests -p 'test_*.py'` | Run the full repo suite after the workflow-contract changes. | `passed` |

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| Root `CURRENT_WORK.md` stops behaving like an active task board and points back to tracked execution docs instead. | repo workflow integrity | `WorkflowIntegrityTests.test_repo_docs_make_repo_scoped_codex_primary_and_global_install_a_bridge` | `passed` |
| `setup-worktree.sh` bootstraps the tracked packet root without creating `.botbrigade/` scratch as if the workflow depended on it. | repo workflow integrity | `WorkflowIntegrityTests.test_setup_worktree_bootstraps_tracked_packet_root_without_botbrigade` | `passed` |
| Task packets stay structurally complete and remain the branch-backed default active packet. | repo workflow integrity | `WorkflowIntegrityTests.test_task_packet_bootstrap_creates_research_note_and_supports_preflight` plus README and task-packet doc assertions | `passed` |
| The workflow guard rejects incomplete plans that are not resumable enough for handoff. | enforcement | `WorkflowEnforcementTests.test_preflight_fails_when_plan_is_missing_resume_sections` | `passed` |
| The install profile still ships the canonical Workflow V2 helper contract after the AGENTS and docs updates. | package-manager behavior | `PackageManagerTests.test_install_into_empty_home_creates_managed_layout` and the full package-manager suite | `passed` |
| The full repo suite still passes after the Phase 1 artifact-model hardening patch. | repo suite | `python3 -m unittest discover -s tests -p 'test_*.py'` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| Every live workflow surface treats tracked execution docs as the canonical shared memory and `.botbrigade/` as scratch only. | Updated docs and skill refs plus `tests.test_workflow_integrity` | `passed` | none |
| Root compatibility shims no longer act like active boards. | `CURRENT_WORK.md` pointer update plus `WorkflowIntegrityTests.test_repo_docs_make_repo_scoped_codex_primary_and_global_install_a_bridge` | `passed` | none |
| The execution templates are operational enough for handoff and interruption recovery. | Updated templates plus `WorkflowIntegrityTests.test_execution_templates_and_codex_app_docs_support_resume_and_handoff` | `passed` | none |
| Workflow scripts and checks reinforce the canonical packet model instead of scratch-first behavior. | Updated setup, validate, and guard scripts plus the workflow test suites | `passed` | none |
| The repo can prove the contract with tests and workflow checks. | Workflow guard scripts plus targeted suites and the full repo suite | `passed` | none |

## Evidence

Verified:
- `./scripts/workflow/preflight.sh --task-id workflow-v2-review` passed.
- `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-review` passed.
- `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-review` passed.
- `./scripts/workflow/commit-check.sh --task-id workflow-v2-review` passed.
- `./scripts/workflow/ship-check.sh --task-id workflow-v2-review` passed.
- `python3 -m unittest tests.test_workflow_integrity -v` passed 13 tests.
- `python3 -m unittest tests.test_workflow_enforcement -v` passed 10 tests.
- `python3 -m unittest tests.test_package_manager -v` passed 10 tests.
- `python3 -m unittest discover -s tests -p 'test_*.py'` passed 33 tests in 5.401 seconds.

## Rollback And Observability Checks

Verified:
- Roll back this slice by reverting the workflow docs, templates, task-packet guidance, setup scripts, guard checks, tests, and ADR-0001 together if the contract proves confusing or over-strict.
- The stop condition is disagreement between the docs, scripts, and tests about what the active packet is or what remains scratch-only.
- The key observable signals are `preflight`, `validate-worktree`, `audit-workflow`, `commit-check`, `ship-check`, the targeted workflow suites, and the full repo suite.

## Coverage Gaps And Follow-Ups

Pending:
- The top-level local packet remains a compatibility mode, so it still needs ongoing dogfooding to make sure it does not drift relative to branch-backed task packets.
