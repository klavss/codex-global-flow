# Test Report

Use this file after each meaningful validation run.

Record one row per command and one row per meaningful behavior scenario.

## Execution Context

- Task ID: `workflow-v2-phase-3`
- Execution packet: `docs/execution/tasks/workflow-v2-phase-3/`
- Branch or worktree: `codex/workflow-v2-review`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-phase-3` | Verify the task packet and required repo workflow surfaces exist before implementation. | `passed` |
| `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-3` | Verify the T2 packet has a ready plan, ADR path, and rollback notes before broad edits. | `passed` |
| `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-3` | Recheck packet freshness and proof coverage after the Phase 3 edits. | `passed` |
| `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-3` | Recheck the non-trivial commit gate against the refreshed packet and proof trail. | `passed` |
| `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-3` | Recheck final merge and completion readiness for the Phase 3 slice. | `passed` |
| `python3 -m unittest tests.test_workflow_integrity -v` | Prove repo-scoped Codex config, helper discoverability, bridge notes, and doc ownership stay aligned. | `passed` |
| `python3 -m unittest tests.test_package_manager -v` | Prove the full global install bridge still installs, preserves config, migrates legacy helper names, and uninstalls correctly. | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: repo-scoped Codex config, helper-role prompts, repo docs, bridge notes, workflow guard logic, and workflow integrity tests
- Chosen test level: repo workflow integrity plus package-manager integration
- Why this level is enough: the slice changes configuration and workflow-control surfaces rather than product runtime logic, so the strongest proof comes from config parsing, doc-parity assertions, guard checks, and installer behavior
- Happy path covered: a trusted clone exposes the expected repo-scoped Codex helpers and the docs point users to the right surfaces
- Edge, failure, or regression covered: the bridge does not drift back to stale helper names or missing historical paths, and the installer still handles legacy bridge migration safely

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| Repo `.codex/config.toml` stays parseable, uses supported keys, and registers the canonical Workflow V2 helper set. | repo workflow integrity | `WorkflowIntegrityTests.test_repo_scoped_codex_config_registers_expected_agents_and_skills` | `passed` |
| Repo helper-role files stay narrow, discoverable, and properly restricted. | repo workflow integrity | `WorkflowIntegrityTests.test_repo_scoped_agent_files_are_narrow_and_guarded` | `passed` |
| Codex workflow docs explain surface ownership, helper boundaries, migration notes, and mixed human plus agent usage. | repo workflow integrity | `WorkflowIntegrityTests.test_execution_templates_and_codex_app_docs_support_resume_and_handoff` | `passed` |
| The repo-first contract stays consistent across AGENTS, README, bridge docs, and install metadata. | repo workflow integrity | `WorkflowIntegrityTests.test_root_agents_and_install_bridge_share_the_repo_first_contract` and `WorkflowIntegrityTests.test_repo_docs_make_repo_scoped_codex_primary_and_global_install_a_bridge` | `passed` |
| The full global install bridge still installs canonical helper names and migrates legacy helper tables safely. | package-manager integration | `PackageManagerTests.test_install_into_empty_home_creates_managed_layout` and `PackageManagerTests.test_upgrade_from_legacy_bridge_migrates_to_canonical_helpers` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| Repo `.codex/config.toml` reads as the canonical trusted-clone Codex surface and matches current Codex docs. | official-doc research note plus `WorkflowIntegrityTests.test_repo_scoped_codex_config_registers_expected_agents_and_skills` | `passed` | none |
| Each repo-scoped helper agent has a narrow, non-overlapping role aligned to one gate or one continuity job. | `.codex/agents/*.toml` updates plus `WorkflowIntegrityTests.test_repo_scoped_agent_files_are_narrow_and_guarded` | `passed` | none |
| `AGENTS.md`, `.codex` surfaces, skill docs, and repo docs reinforce each other instead of repeating the same guidance in different words. | `WorkflowIntegrityTests.test_root_agents_and_install_bridge_share_the_repo_first_contract` and `WorkflowIntegrityTests.test_execution_templates_and_codex_app_docs_support_resume_and_handoff` | `passed` | none |
| The package bridge is documented and tested as a temporary compatibility layer, not the authoring source of truth. | `package/codex-home/README.md`, bridge fragment comments, `WorkflowIntegrityTests.test_global_install_bridge_uses_canonical_workflow_v2_helpers`, and `tests.test_package_manager` | `passed` | none |
| The repo tells users clearly how to run Workflow V2 in the Codex app, including stage-to-agent mapping and mixed human plus agent collaboration. | `docs/codex-app-workflow.md`, `README.md`, `.codex/README.md`, and integrity tests | `passed` | none |

## Evidence

Verified:
- `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-phase-3` passed.
- `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-3` passed.
- `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-3` passed.
- `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-3` passed.
- `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-3` passed.
- `python3 -m unittest tests.test_workflow_integrity -v` passed 13 tests.
- `python3 -m unittest tests.test_package_manager -v` passed 10 tests.

## Rollback And Observability Checks

Verified:
- Roll back this slice by reverting the repo-scoped Codex config, helper-role prompts, docs, bridge notes, workflow-guard update, and integrity-test updates together.
- The stop condition is disagreement between repo policy, repo-scoped `.codex`, bridge notes, and tests about which surfaces are canonical versus bridge-only.
- The key observable signals are `preflight`, `audit-workflow`, `commit-check`, `ship-check`, the integrity suite, and the package-manager suite.

## Coverage Gaps And Follow-Ups

Pending:
- The bridge remains intentionally temporary, so future install-surface simplification is still a product choice for a later slice rather than an unproven gap in this one.
