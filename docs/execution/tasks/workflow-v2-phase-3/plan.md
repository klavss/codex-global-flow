# Plan

Use this file as the accepted execution contract for the current slice.

A fresh agent should be able to resume from the working tree and this plan alone.

Refresh it before broad implementation starts and whenever scope, proof, ADR path, rollback story, or affected surfaces change.

## Objective

Verified:
- Implement Phase 3 of Workflow V2 by making repo-scoped Codex surfaces the clear first-class path for this repository, while keeping the remaining global-install bridge honest, limited, and documented as secondary.

## Tier And Entry Check

- Task ID: `workflow-v2-phase-3`
- Selected tier: `T2`
- Why this tier: the slice changes repo policy, Codex app wiring, helper-agent guidance, install-bridge expectations, validation rules, and maintainer-facing documentation.
- Why a lower tier is not enough: the blast radius crosses workflow contracts, compatibility guidance, installer behavior, and the repo's own execution model.
- Owner: main Codex write lane
- Isolation expectation: keep one owner in the write lane; record `single-thread fallback` because this client policy only allows spawned helpers when the user explicitly asks for delegation.
- Execution packet: `docs/execution/tasks/workflow-v2-phase-3/`

## Accepted Execution Brief

Verified:
- Audit the current `.codex/`, `.agents/`, `package/codex-home/`, workflow docs, and tests as one system.
- Tighten `.codex/config.toml` and `.codex/agents/*.toml` so the repo-scoped Codex path is narrow, opinionated, and aligned to the gate model.
- Reduce AGENTS-level duplication by making `AGENTS.md` the repo policy layer and pushing detailed app-routing and migration guidance into the Codex workflow docs.
- Keep `.agents/skills/*` as the canonical skill source, keep repo `.codex/` as the canonical trusted-clone app surface, and keep `package/codex-home/*` only as a temporary bridge for the older full-install path.
- Update validation and install tests so they prove the surfaces that really exist now, not a half-migrated bridge story.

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
| Repo `.codex/config.toml` reads as the canonical trusted-clone Codex surface and matches current Codex docs. | Updated `.codex/config.toml`, `.codex/README.md`, `docs/codex-app-workflow.md`, official-doc research note, and targeted integrity tests. | Repo docs claim support for config keys or app behavior that current Codex docs no longer describe. | owner | `passed` |
| Each repo-scoped helper agent has a narrow, non-overlapping role aligned to one gate or one continuity job. | Updated `.codex/agents/*.toml` plus integrity tests that check naming, read-only or write restrictions, and role wording. | Helpers drift into duplicate review lanes, hidden write lanes, or conflicting responsibilities. | owner | `passed` |
| `AGENTS.md`, `.codex` surfaces, skill docs, and repo docs reinforce each other instead of repeating the same guidance in different words. | Updated `AGENTS.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, README sections, and integrity tests. | Repo policy and app docs disagree about what is canonical, what is detailed reference material, or which surface owns which rule. | owner | `passed` |
| The package bridge is documented and tested as a temporary compatibility layer, not the authoring source of truth. | Updated `package/codex-home/*`, `package/install-spec.json`, README and Codex workflow docs, `scripts/workflow/workflow_guard.py`, and package-manager tests. | Install guidance still points at stale bridge files, or tests keep validating legacy paths that no longer represent shipped behavior. | owner | `passed` |
| The repo tells users clearly how to run Workflow V2 in the Codex app, including stage-to-agent mapping and mixed human plus agent collaboration. | Updated `docs/codex-app-workflow.md`, README, `.codex/README.md`, and integrity tests. | Users can trust the repo but still cannot tell which helper to use, when not to use it, or how the bridge differs from repo-first operation. | owner | `passed` |

## Constraints And Assumptions

Verified:
- Keep one owner in the write lane.
- Preserve mixed human plus agent collaboration instead of assuming full automation.
- Do not make the bridge look more canonical than the repo-local `.codex/` path.
- Keep `.agents/skills/*` as the canonical skill authoring surface.
- Do not create helper overlap without a clear gate purpose.

Inferred:
- The current repo already contains most Phase 3 surfaces, so this slice is primarily a coherence and migration-hardening pass rather than a greenfield build.
- Updating ADR-0003 should be sufficient unless the bridge strategy changes more deeply than expected.

## Non-Goals

- No new global-install product redesign beyond the compatibility notes, bridge metadata, and test updates needed to keep the current install story honest.
- No new recurring automation schedules.
- No attempt to make helper agents automatic background lanes; they stay explicit tools for the owner to invoke.
- No broad model-selection or provider redesign.

## Research Triggers

| Trigger category | Why it applies here | Source to check | Owner | Status |
| --- | --- | --- | --- | --- |
| framework or library selection | not the main risk in this slice | n/a | owner | `not-needed` |
| major architecture decision | the slice clarifies which surfaces are canonical, bridge-only, or deprecated | `docs/workflow-v2-design.md`, ADR-0003, ADR-0008, and current repo surfaces | owner | `done` |
| performance-sensitive work | not a main concern here | n/a | owner | `not-needed` |
| security-sensitive work | the slice touches trust, approvals, and read-only helper expectations | official Codex config and hooks docs plus local workflow docs | owner | `done` |
| migration or data-model change | the install bridge and workflow-guard surface both carry migration behavior | `package/install-spec.json`, `scripts/package_manager.py`, `scripts/workflow/workflow_guard.py`, and package tests | owner | `done` |
| testing-strategy uncertainty | the slice needs the smallest useful integrity and package-manager coverage for repo-first guidance | `tests/test_workflow_integrity.py` and `tests/test_package_manager.py` | owner | `done` |
| UX, DX, or operator-surface choice | the main user-facing outcome is how people run the workflow in the Codex app | `README.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, and `AGENTS.md` | owner | `done` |
| Codex capability or tooling behavior | the task depends on current Codex config, trust, hooks, slash commands, and repo-scoped behavior | official OpenAI Codex config reference, slash-command docs, and AGENTS docs | owner | `done` |
| unknown or evolving domain | Codex hooks and feature flags remain under active product change | official OpenAI Codex docs | owner | `done` |

Research update rule:
- Create or refresh `research-note.md` only when a trigger fires and the findings could change scope, proof, risks, ADRs, or rollout.
- If research only confirms the current plan, summarize that here instead of creating extra noise.
- If research changes an architecture, dependency, control-surface, migration, or rollback decision, update the ADR too.

## Architecture And Control-Surface Triggers

- Architecture gate required: yes
- Triggered by: repo-scoped Codex control surfaces, helper topology, install-bridge boundaries, and migration guidance
- Stable boundaries or invariants: keep one owner in the write lane; keep review, research, context, and steward helpers read-only; keep `implementation_worker` optional and explicitly bounded; keep `.codex/` canonical for trusted clones; keep `.agents/skills/*` canonical for skill authoring; keep `package/codex-home/*` bridge-only
- Rejected options worth recording: moving skills into `.codex/`, keeping AGENTS and app docs fully duplicated, or making the bridge the authoring source of truth
- Compatibility, migration, or control-surface constraints: current global-install users still need a coherent reinstall and uninstall path, but new workflow authoring should happen in repo-scoped `.codex/` and docs

## ADR And Architecture Decision Record

- ADR required: yes
- Why: this slice refines the repo-scoped Codex topology and the bridge boundary for a T2 workflow surface
- Path: `docs/adr/ADR-0003-repo-scoped-codex-config-and-agent-topology.md`
- Status: `update-if-needed`
- Decision owner: workflow owner

## Rollback, Reversibility, And Observability

Verified:
- Rollback owner: workflow owner
- Rollback action: revert the repo-scoped Codex config, helper-agent definitions, docs, workflow-guard adjustments, package bridge notes, and test updates together
- Reversibility limits: bridge wording and tests must roll back with the docs and config, otherwise the repo will describe one topology while validating another
- Stop condition: hold completion if `AGENTS.md`, `.codex/config.toml`, `.codex/agents/*.toml`, bridge docs, and tests disagree about which surfaces are canonical versus bridge-only
- Observability signals to watch: `validate-worktree`, `preflight`, `audit-workflow`, targeted workflow integrity tests, targeted package-manager tests, and any failures that show stale bridge assumptions
- Expected failure modes: lingering overlap between AGENTS and Codex docs, stale bridge references in guards or tests, helper instructions that duplicate each other, or docs that overstate unsupported Codex behavior

## Affected Surfaces

- `AGENTS.md`
- `.codex/config.toml`
- `.codex/README.md`
- `.codex/agents/*.toml`
- `.agents/skills/botbrigade/**`
- `README.md`
- `docs/codex-app-workflow.md`
- `docs/workflow-v2-design.md`
- `docs/adr/ADR-0003-repo-scoped-codex-config-and-agent-topology.md`
- `package/codex-home/*`
- `package/install-spec.json`
- `scripts/workflow/workflow_guard.py`
- `tests/test_workflow_integrity.py`
- `tests/test_package_manager.py`

## Milestones And Review Loops

1. [ ] Refresh the Phase 3 task packet and lock the repo-first versus bridge decisions.
2. [ ] Tighten `.codex/config.toml` and `.codex/agents/*.toml`, then align AGENTS and skill language to the same gate model.
3. [ ] Update README and Codex workflow docs so users can run the repo-scoped path confidently and understand the temporary bridge story.
4. [ ] Update guard and package-manager coverage for the current bridge contract.
5. [ ] Run workflow checks and targeted tests, then refresh closeout artifacts with exact evidence and residual risks.

Continuation rule:
- Do not continue to the next meaningful slice until the packet, proof notes, review notes, drift rationale, and reopen status are current.

## Codex App Routing

- Owner lane: main Codex thread
- Recommended repo `.codex` helpers: `planner`, `clean_slate_reviewer`, `architecture_reviewer`, `qa_reviewer`, `code_reviewer`, `docs_researcher`, `context_keeper`, and `workflow_steward` as explicit read-only lanes; actual execution in this run uses recorded `single-thread fallback`
- Useful slash commands: `/status`, `/debug-config`, `/plan`, `/agent`, `/review`, `/diff`, `/compact`, `/resume`
- Suggested branch: `codex/workflow-v2-phase-3`
- Suggested worktree: `../worktrees/workflow-v2-phase-3`
- Handoff or resume note: this packet is the canonical shared memory for the Phase 3 slice even though the current branch name remains `codex/workflow-v2-review`

## Validation Strategy

- Workflow gate commands:
  - `./scripts/workflow/validate-worktree.sh --task-id workflow-v2-phase-3`
  - `./scripts/workflow/preflight.sh --task-id workflow-v2-phase-3`
  - `./scripts/workflow/audit-workflow.sh --task-id workflow-v2-phase-3`
  - `./scripts/workflow/commit-check.sh --task-id workflow-v2-phase-3`
  - `./scripts/workflow/ship-check.sh --task-id workflow-v2-phase-3`
- Targeted automated proof:
  - `python3 -m unittest tests.test_workflow_integrity -v`
  - `python3 -m unittest tests.test_package_manager -v`
- Happy path:
  - trusted repo users can load repo `.codex` config, find the expected helpers, and follow the documented stage mapping
- Edge or regression coverage:
  - bridge notes and tests do not drift back to legacy helper names or missing bridge files
  - helper roles do not overlap or silently open a second write lane
  - repo policy and app docs do not disagree about where to look next

## Docs, Rollout, And Deferred Impact

- This slice will update repo policy, Codex app docs, package bridge notes, and test expectations because the maintainer-facing workflow contract changes.
- No `CHANGELOG.md` update is expected because the repo does not use one as the active release-history surface.
- If the bridge still carries too much legacy complexity after this pass, that should return to backlog as later install-surface cleanup instead of broadening this slice further.

## Resume Guide

- Start with `docs/execution/tasks/workflow-v2-phase-3/working-memory.md` and this plan.
- Then inspect `.codex/config.toml`, `.codex/agents/*.toml`, `AGENTS.md`, `docs/codex-app-workflow.md`, `README.md`, `package/install-spec.json`, `package/codex-home/config.workflow.toml`, `scripts/workflow/workflow_guard.py`, and the two targeted test files.
- Official-current behavior already checked for this slice: project `.codex/config.toml` only loads in trusted repos; `agents.<name>.config_file`, `description`, and `nickname_candidates` are supported; `features.codex_hooks` enables `hooks.json`; `/status`, `/debug-config`, `/plan`, `/agent`, and `/review` are current built-in commands.
