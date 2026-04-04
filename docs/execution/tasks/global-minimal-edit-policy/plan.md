# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

## Objective

Verified:
- Make Codex prefer in-place edits for small and moderate changes across the managed global prompt surface, keep the write-lane helper prompts aligned with that policy, and lock the behavior in with focused tests and a live reinstall.

## Tier And Entry Check

- Task ID: `global-minimal-edit-policy`
- Selected tier: `T2`
- Why this tier: the slice changes installer-managed global prompt surfaces, helper prompts, and the supported live managed-home install path.
- Why a lower tier is not enough: the blast radius crosses workflow control surfaces and install behavior, not just isolated repo code.
- Owner: main Codex write lane
- Isolation expectation: single-thread fallback on `main`; keep the slice focused and avoid unrelated workflow-surface edits.
- Execution packet: `docs/execution/tasks/global-minimal-edit-policy/`

## Accepted Execution Brief

Verified:
- Add a new `## Editing Policy` section to the portable global AGENTS surface with the exact user-approved wording.
- Add the matching in-place-edit rules to both implementation-worker prompt files so repo and packaged copies stay identical.
- Leave repo root `AGENTS.md`, hooks, and config files unchanged.
- Refresh the live managed home install with `scripts/package_manager.py install`.
- Add focused assertions in the workflow-integrity and package-manager tests so the policy cannot drift silently.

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
| The portable global AGENTS surface contains the exact minimal-edit policy text in the right section boundary. | File diff plus integrity-test assertions on `package/codex-home/AGENTS.md`. | The policy lands in the wrong surface, drifts in wording, or loses key lines like `apply_patch` or the no-delete-recreate rule. | owner | `passed` |
| Both implementation-worker prompts contain the new in-place-edit rules and remain byte-for-byte aligned. | File diff plus equality assertions already present in `tests/test_workflow_integrity.py`. | Repo and packaged helper prompts diverge, or the helper still allows delete-and-recreate edits without guidance. | owner | `passed` |
| The targeted tests prevent prompt-surface drift. | `python3 -m unittest tests.test_workflow_integrity tests.test_package_manager` | The installer or integrity suite stops checking for the minimal-edit policy markers. | owner | `passed` |
| The managed home install picks up the new policy through the supported installer path. | Install dry-run, live `install`, and `sed -n '1,220p' ~/.codex/AGENTS.md` showing `## Editing Policy`. | The repo changes pass tests but the live managed `~/.codex/AGENTS.md` stays stale or points at the wrong source. | owner | `passed` |

## Constraints And Assumptions

Verified:
- The user explicitly wants prompt-only behavior changes, not new hooks or config enforcement.
- The live `~/.codex/AGENTS.md` is installer-managed and currently symlinked to the packaged portable global base under the managed install repo.
- The user explicitly wants the live rollout to happen through repo change plus reinstall from this repo source.

Inferred:
- A small control-surface ADR is worth adding because the repo treats `T2` control-surface work as ADR-backed, even when the code change itself is small.
- No README or public release-history update is needed because the layer ownership and install flow stay the same; only prompt content and tests change.

## Non-Goals

- No changes to root `AGENTS.md`.
- No new hook logic in `~/.codex/hooks.json` or repo `.codex/hooks.json`.
- No changes to repo or home `config.toml`.
- No broader installer redesign, helper-topology migration, or workflow-doc rewrite.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not applicable | n/a | owner | `not-needed` |
| major architecture decision | the slice decides which prompt surface owns this global policy | `package/codex-home/README.md`, `docs/codex-app-workflow.md`, and existing ADRs about the portable global base | owner | `done` |
| performance-sensitive work | not applicable | n/a | owner | `not-needed` |
| security-sensitive work | limited relevance because install touches managed home state | `scripts/package_manager.py` and current install help | owner | `done` |
| migration or data-model change | the live rollout relies on reinstall behavior rather than hand-editing managed files | `package/install-spec.json`, `scripts/package_manager.py`, and current managed symlink state | owner | `done` |
| testing-strategy uncertainty | the smallest stable proof is not obvious without checking the existing tests | `tests/test_workflow_integrity.py` and `tests/test_package_manager.py` | owner | `done` |
| UX, DX, or operator-surface choice | this slice directly changes how Codex is instructed to edit files globally | official Codex config, best-practices, apply-patch, and hooks docs | owner | `done` |
| Codex capability or tooling behavior | the no-hooks choice depends on current hook limitations and config layering | official Codex docs for config, hooks, and apply-patch | owner | `done` |
| unknown or evolving domain | Codex hook behavior and config layering can change over time | official Codex docs | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: `yes`
- Triggered by: deciding which instruction surface owns the minimal-edit policy and confirming that hooks/config stay out of scope.
- Stable boundaries or invariants: keep root `AGENTS.md` repo-specific; keep the portable global base repo-agnostic; keep the change prompt-only; keep the live rollout on the supported installer path.
- Rejected options worth recording: root `AGENTS.md`, global or repo hook enforcement, config-based prompt overrides, and direct manual edits to `~/.codex/AGENTS.md`.
- Compatibility, migration, or control-surface constraints: the portable global base must remain free of repo-specific paths or task-packet rules; reinstall may refresh deprecated managed helper links, but that is acceptable in the chosen rollout.

## ADR And Architecture Decision Record

- ADR required: `yes`
- Why: this `T2` slice changes workflow control surfaces and records where the minimal-edit policy belongs.
- Path: `docs/adr/ADR-0012-global-minimal-edit-policy-surface.md`
- Status: `accepted`
- Decision owner: workflow owner

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: workflow owner
- Rollback action: revert the AGENTS prompt change, both implementation-worker prompt changes, the targeted test updates, the task packet notes, and the ADR together, then reinstall from the reverted repo source if the live managed home state also needs rollback.
- Reversibility limits: the repo changes and the live managed home reinstall should move together; otherwise the source of truth and the installed behavior can drift apart.
- Stop condition: hold closeout if the prompt surfaces and tests disagree, or if the live `~/.codex/AGENTS.md` does not show the new `## Editing Policy` after reinstall.
- Observability signals to watch: targeted unittest output, `install --dry-run` output, `install` output, and the live `~/.codex/AGENTS.md` contents.
- Expected failure modes: the policy lands only in repo files but not the managed install, the worker prompts diverge, or test assertions miss the new markers and allow future drift.

## Affected Surfaces

- `package/codex-home/AGENTS.md`
- `.codex/agents/implementation_worker.toml`
- `package/codex-home/agents/implementation_worker.toml`
- `tests/test_workflow_integrity.py`
- `tests/test_package_manager.py`
- `docs/adr/ADR-0012-global-minimal-edit-policy-surface.md`
- `docs/execution/tasks/global-minimal-edit-policy/*`

## Milestones And Review Loops

1. [x] Refresh the task packet and ADR so the `T2` preflight can pass.
2. [x] Patch the portable global AGENTS surface and both implementation-worker prompts.
3. [x] Update the two targeted tests.
4. [x] Run proof: preflight, targeted tests, install dry-run, live reinstall, and managed-file verification.
5. [x] Refresh test, review, and rollout artifacts before final closeout.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: planner, docs researcher, reviewer, and QA in a helper-capable run; this slice records single-thread fallback because subagents are not being used here
- Useful slash commands: `/status`, `/diff`, and `/review`
- Suggested branch: `codex/global-minimal-edit-policy`
- Suggested worktree: `../worktrees/global-minimal-edit-policy`
- Handoff or resume note: start from this packet and the new ADR; then inspect the three prompt surfaces and the two test files.

## Validation Strategy

- Workflow gate command:
  - `./scripts/workflow/preflight.sh --task-id global-minimal-edit-policy`
- Targeted automated proof:
  - `python3 -m unittest tests.test_workflow_integrity tests.test_package_manager`
- Install proof:
  - `python3 scripts/package_manager.py install --source /Users/klavss/codex-global-flow --profile full --dry-run --yes`
  - `python3 scripts/package_manager.py install --source /Users/klavss/codex-global-flow --profile full --yes`
  - `sed -n '1,220p' ~/.codex/AGENTS.md`
- Happy path:
  - the portable global AGENTS surface and both worker prompts include the new guidance, the tests pass, and the live managed home install shows the policy after reinstall
- Edge or regression coverage:
  - root `AGENTS.md` remains unchanged
  - no hooks or config files are touched
  - the install path still uses the supported package-manager command rather than a manual edit

## Docs, Rollout, And Deferred Impact

- Refresh the task-packet `release-rollout-note.md` because this is a `T2` workflow-control-surface slice.
- No README, changelog, or hook-doc update is planned because the ownership boundary and install flow remain the same.
- If future Codex releases add hook coverage for patch edits, that should be a separate follow-up slice rather than folded into this prompt-only rollout.

## Resume Guide

- Start with `docs/execution/tasks/global-minimal-edit-policy/working-memory.md`, this plan, and `docs/adr/ADR-0012-global-minimal-edit-policy-surface.md`.
- Then inspect `package/codex-home/AGENTS.md`, `.codex/agents/implementation_worker.toml`, `package/codex-home/agents/implementation_worker.toml`, `tests/test_workflow_integrity.py`, and `tests/test_package_manager.py`.
- After edits, rerun preflight, the targeted tests, install dry-run, live reinstall, and `sed -n '1,220p' ~/.codex/AGENTS.md`.
