# Test Report

Use this file after each meaningful validation run.

Record one row per command and one row per meaningful behavior scenario.

## Execution Context

- Task ID: `workflow-v2-phase-4`
- Execution packet: `docs/execution/tasks/workflow-v2-phase-4/`
- Branch or worktree: `codex/workflow-v2-review`

## Commands

| Command | Purpose | Result |
| --- | --- | --- |
| `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-phase-4` | Verify the Phase 4 packet and required workflow surfaces exist after refreshing the packet. | `passed` |
| `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-4` | Verify the T2 packet has a ready plan, ADR path, and rollback notes before broad edits. | `passed` |
| `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-4` | Recheck packet freshness and proof coverage after the Phase 4 edits. | `passed` |
| `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-4` | Recheck the non-trivial commit gate against the refreshed packet and proof trail. | `passed` |
| `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-4` | Recheck final merge and completion readiness for the Phase 4 slice. | `passed` |
| `python3 -m unittest tests.test_workflow_integrity -v` | Prove the docs, scripts, bridge notes, and worktree bootstrap contract stay aligned. | `passed` |

## Changed Surface And Test-Level Rationale

- Changed surface: worktree protocol docs, Codex app docs, ADR-0004, README surfaces, task-packet docs, bootstrap scripts, and integrity tests
- Chosen test level: repo workflow integrity plus direct workflow gate commands
- Why this level is enough: the slice changes documentation and shell-script workflow surfaces, so the highest-value proof is command-level contract checks and repo integrity assertions rather than application runtime tests
- Happy path covered: a named task packet can be bootstrapped and structurally validated, and the docs describe a practical Codex app worktree flow
- Edge, failure, or regression covered: detached-head worktrees, ignored scratch during handoff, and local-mode automation risks are now locked into the docs and bootstrap contract

## Behavior Matrix

| Scenario | Level | Evidence | Status |
| --- | --- | --- | --- |
| Worktree protocol docs include branch naming, detached-head, handoff, and automation guidance. | repo workflow integrity | `WorkflowIntegrityTests.test_worktree_protocol_and_scripts_support_bootstrap_and_handoff` | `passed` |
| `setup-worktree.sh` prepares the tracked task root without treating `.botbrigade/` as canonical. | repo workflow integrity | `WorkflowIntegrityTests.test_setup_worktree_bootstraps_tracked_packet_root_without_botbrigade` | `passed` |
| `setup-worktree.sh` can bootstrap and validate a named task packet in one command. | repo workflow integrity | `WorkflowIntegrityTests.test_setup_worktree_can_bootstrap_and_validate_named_task_packet` | `passed` |
| A named task packet still includes `research-note.md` and can pass preflight once the packet is refreshed. | repo workflow integrity | `WorkflowIntegrityTests.test_task_packet_bootstrap_creates_research_note_and_supports_preflight` | `passed` |
| Repo docs keep the repo-scoped Codex path primary while staying honest about bridge and app-action limits. | repo workflow integrity | `WorkflowIntegrityTests.test_repo_docs_make_repo_scoped_codex_primary_and_global_install_a_bridge` and `WorkflowIntegrityTests.test_execution_templates_and_codex_app_docs_support_resume_and_handoff` | `passed` |

## Acceptance Criteria Trace

| Acceptance criterion | Evidence | Status | Gap |
| --- | --- | --- | --- |
| The worktree protocol tells users when to stay local, when to open a worktree, when to use automation-on-worktree, and what must be true before broad implementation starts. | `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, and `WorkflowIntegrityTests.test_worktree_protocol_and_scripts_support_bootstrap_and_handoff` | `passed` | none |
| Bootstrap scripts support predictable new-worktree setup and a low-friction task-packet bootstrap path. | `scripts/workflow/setup-worktree.sh`, `scripts/workflow/validate-worktree.sh`, and `WorkflowIntegrityTests.test_setup_worktree_can_bootstrap_and_validate_named_task_packet` | `passed` | none |
| Canonical packet memory stays handoff-safe across Local, Worktree, and background automation. | updated worktree docs plus `WorkflowIntegrityTests.test_worktree_protocol_and_scripts_support_bootstrap_and_handoff` | `passed` | none |
| The repo gives a practical Codex app workflow with clear local-environment and quick-action guidance without inventing an undocumented config file. | `README.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, the research note, and the integrity suite | `passed` | none |
| Tests prove the new operational path stays aligned as the docs and scripts evolve. | `python3 -m unittest tests.test_workflow_integrity -v` | `passed` | none |

## Evidence

Verified:
- `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-phase-4` passed.
- `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-4` passed.
- `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-4` passed.
- `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-4` passed.
- `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-4` passed.
- `python3 -m unittest tests.test_workflow_integrity -v` passed 14 tests.

## Rollback And Observability Checks

Verified:
- Roll back this slice by reverting the Phase 4 doc, script, ADR, and integrity-test updates together.
- The stop condition is disagreement between the protocol docs, Codex app docs, bootstrap scripts, and integrity suite about how a worktree-backed task should start and hand off.
- The key observable signals are `validate-worktree`, `preflight`, the integrity suite, and any future reports that users cannot complete a detached-head worktree handoff safely.

## Coverage Gaps And Follow-Ups

Pending:
- If official Codex docs later publish a stable local-environment config filename or schema, the repo can decide whether a checked-in generated file becomes worth adopting.
