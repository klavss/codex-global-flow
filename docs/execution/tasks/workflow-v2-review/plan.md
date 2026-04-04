# Plan

## Objective

Verified:
- Resolve the final merge blocker in the fresh repo-bootstrap path without reopening Workflow V2 design.
- Keep `setup-worktree.sh` lightweight and truthful for repos bootstrapped by the repo workflow-kit lifecycle.
- Refresh the task packet and evidence so the branch closeout matches the real fixed behavior.

## Tier And Entry Check

- Task ID: `workflow-v2-review`
- Selected tier: `T2`
- Why this tier: this slice changes workflow bootstrap behavior, repo-test helper behavior, and maintainer-facing workflow docs
- Why a lower tier is not enough: the blast radius crosses repo bootstrap, worktree onboarding, and final merge evidence
- Owner: main Codex write lane
- Isolation expectation: one owner in the write lane; record `single-thread fallback` because helper delegation is not allowed in this session
- Execution packet: `docs/execution/tasks/workflow-v2-review`

## Accepted Execution Brief

Verified:
- Inspect the listed workflow scripts, package-manager lifecycle surface, docs, and relevant tests.
- Confirm whether the real blocker is only the hard requirement in `setup-worktree.sh` or also the nearby assumptions in `run-repo-tests.sh` and the worktree docs.
- Prefer the smallest coherent fix:
  - relax the bootstrap hard requirement
  - keep `setup-worktree.sh` lightweight
  - do not broaden repo-kit packaging unless the existing contract cannot be made truthful otherwise
- Re-run the fresh temp-repo bootstrap path end to end after the fix.
- Re-run the required workflow gates on this branch.
- Run the smallest relevant Python tests first, then expand to the full suite because the change touches shared workflow behavior.

## Plan Acceptance Criteria

- A fresh agent can resume from the working tree and this plan alone.
- The documented fresh repo workflow is honest for a repo created through `python3 scripts/package_manager.py init`.
- The final evidence set proves both the blocker fix and the surrounding workflow contract.

## Success Criteria

| Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |
| --- | --- | --- | --- | --- |
| A fresh temp repo can follow the documented bootstrap path. | Real temp-repo run of `init`, `setup-worktree.sh`, `init-task-packet.sh`, `validate-worktree.sh`, and `doctor`. | A newly bootstrapped repo still stops on a missing workflow test file or another hidden assumption. | owner | `verified` |
| `setup-worktree.sh` stays lightweight and no longer depends on repo-local workflow tests. | Script diff plus integrity coverage that no longer copies `tests/test_workflow_integrity.py` into the temp repo. | The script still requires source-repo-only test surfaces, or the fix quietly broadens repo-kit packaging. | owner | `verified` |
| `run-repo-tests.sh` behaves coherently for a fresh bootstrapped repo. | Temp-repo run plus targeted test coverage for the no-`tests/` case. | The helper still crashes in a bootstrapped repo with no `tests/` directory, while docs keep teaching it. | owner | `verified` |
| Worktree docs teach the corrected path honestly. | Updated `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, and script next-step text. | Docs keep teaching `run-repo-tests.sh` or bootstrap requirements as unconditional when the repo surface may not exist yet. | owner | `verified` |
| The branch still passes its required workflow and regression proof. | `preflight.sh`, `validate-worktree.sh`, `audit-workflow.sh`, `commit-check.sh`, `ship-check.sh`, targeted tests, and full unittest discovery. | The blocker fix breaks shared workflow behavior or leaves the active packet stale. | owner | `verified` |

## Constraints And Assumptions

Verified:
- Do not redesign Workflow V2.
- Do not reopen broader repo-kit or task-packet design questions.
- Do not broaden repo-kit packaging with copied workflow-test files unless the smaller contract fix fails.
- Keep the final change merge-oriented and minimal.

Inferred:
- The root mismatch is between repo-kit bootstrap promises and the assumptions inside `setup-worktree.sh`, `run-repo-tests.sh`, and nearby docs.
- A truthful skip for repos with no `tests/` directory is smaller and cleaner than shipping repo-specific workflow tests into every bootstrapped target repo.

## Non-Goals

- Do not create a new repo bootstrap surface.
- Do not copy this repo's workflow tests into target repos unless forced by proof.
- Do not redesign `run-repo-tests.sh` into a general multi-framework test runner.
- Do not reopen ADR scope unless the fix crosses into a new control-surface decision.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| workflow-contract change | the blocker is about live bootstrap promises versus actual script behavior | listed scripts, worktree docs, packet docs, and package-manager lifecycle contract | owner | `done` |
| testing-strategy uncertainty | the blocker needs the smallest useful regression coverage plus a real temp-repo repro | `tests/test_package_manager.py`, `tests/test_workflow_integrity.py`, and the temp-repo smoke path | owner | `done` |
| UX, DX, or operator-surface choice | the next-step wording must stay honest for a fresh repo with no test surface yet | `setup-worktree.sh`, `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, `README.md`, and `.codex/README.md` | owner | `done` |

Research update rule:
- Refresh `research-note.md` only if findings change scope, proof, or the ADR path.
- Keep the note short and local because this blocker is resolved inside repo-owned surfaces.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: workflow bootstrap behavior, repo-test helper behavior, and maintainer-facing worktree guidance
- Stable boundaries or invariants:
  - repo-kit `init` bootstraps workflow surfaces, not repo-specific workflow tests
  - `setup-worktree.sh` stays lightweight
  - task-packet init stays separate
  - docs must not promise a mandatory test surface that the repo-kit lifecycle does not install
- Rejected options worth recording:
  - package `tests/test_workflow_integrity.py` into target repos by default
  - broaden `run-repo-tests.sh` into a larger framework-detection project
  - reopen the repo-kit design instead of fixing the concrete contract mismatch

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this `T2` fix changes workflow-control surfaces and is governed by the accepted repo-kit lifecycle decision
- Path: `docs/adr/ADR-0011-repo-workflow-kit-lifecycle.md`
- Status: `accepted`
- Existing decisions checked: `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md` and `docs/adr/ADR-0011-repo-workflow-kit-lifecycle.md`
- Decision owner: workflow owner

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: workflow owner
- Rollback action: revert the bootstrap helper, repo-test helper, matching docs, tests, and packet updates together
- Reversibility limits: the scripts, docs, and packet evidence need to move together or the repo will become dishonest again
- Stop condition: hold if the fresh temp-repo bootstrap path still depends on missing repo-local tests, or if the docs still overpromise the repo-test helper
- Observability signals to watch: fresh temp-repo bootstrap proof, the five workflow gate scripts, and `python3 -m unittest discover -s tests -p 'test_*.py'`
- Expected failure modes: hidden repo-test assumptions in bootstrap scripts, docs that still teach repo tests as unconditional, or regressions in named task-packet bootstrap and validation

## Affected Surfaces

- `scripts/workflow/setup-worktree.sh`
- `scripts/workflow/run-repo-tests.sh`
- `docs/worktree-protocol.md`
- `docs/codex-app-workflow.md`
- `tests/test_package_manager.py`
- `tests/test_workflow_integrity.py`
- `docs/execution/tasks/workflow-v2-review/*`

## Milestones And Review Loops

1. [x] Reproduce the blocker in a fresh repo bootstrapped with `package_manager.py init`.
2. [x] Implement the smallest coherent script and doc fix.
3. [x] Prove the targeted regression cases around bootstrap and repo-test skipping.
4. [x] Re-run the required branch workflow gates and full unittest discovery.
5. [x] Refresh the packet closeout docs with the corrected proof.

Continuation rule:
- Do not return to merge closeout until the temp-repo repro, branch workflow gates, full suite, and packet truth all agree.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: none in this session because helper delegation is not allowed
- Useful slash commands: `/status`, `/diff`, `/review`
- Suggested branch: `codex/workflow-v2-review`
- Suggested worktree: `../worktrees/workflow-v2-review`
- Handoff or resume note: start with the temp-repo repro results, then compare `setup-worktree.sh`, `run-repo-tests.sh`, and the updated worktree docs together

## Validation Strategy

- Fresh temp-repo bootstrap repro:
  - create a temporary Git repo
  - run `python3 scripts/package_manager.py init --repo <temp-repo> --source <this-repo>`
  - run `./scripts/workflow/setup-worktree.sh`
  - run `./scripts/workflow/init-task-packet.sh --task-id <temp-task> --tier T1 --mode worktree`
  - run `./scripts/workflow/validate-worktree.sh --task-id <temp-task>`
  - run `python3 scripts/package_manager.py doctor`
  - run `./scripts/workflow/run-repo-tests.sh`
- Branch workflow gates:
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-review`
  - `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-review`
  - `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-review`
  - `./scripts/workflow/commit-check.sh --task-id workflow-v2-review`
  - `./scripts/workflow/ship-check.sh --task-id workflow-v2-review`
- Smallest relevant tests:
  - targeted `tests.test_package_manager`
  - targeted `tests.test_workflow_integrity`
- Expanded suite:
  - `python3 -m unittest discover -s tests -p 'test_*.py'`
- Happy path:
  - fresh repo bootstrap succeeds without copied workflow tests
  - docs point to the corrected bootstrap path honestly
  - repo-test helper skips cleanly when the repo has no `tests/` directory yet
- Edge or regression path:
  - named task-packet bootstrap still works
  - docs and tests do not quietly drift back to requiring `tests/test_workflow_integrity.py`

## Docs, Rollout, And Deferred Impact

- Update the worktree docs because the user-facing next-step flow changed.
- Update the active packet because the prior closeout state is no longer truthful.
- No `CHANGELOG.md` update is needed because this repo does not use one.
- No new backlog item is needed unless the fix exposes another bootstrap mismatch.

## Resume Guide

- Start with `scripts/workflow/setup-worktree.sh`, `scripts/workflow/run-repo-tests.sh`, and the temp-repo repro output.
- Then check `docs/worktree-protocol.md`, `docs/codex-app-workflow.md`, `tests/test_package_manager.py`, and `tests/test_workflow_integrity.py`.
- Use the branch workflow gates and the full unittest discovery run as the final merge proof.
