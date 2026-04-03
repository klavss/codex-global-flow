# Working Memory

## Task Snapshot

- Task ID: `workflow-v2-install-bridge`
- Task: Make the repo GitHub-ready and locally installable again by aligning the full install bridge with the canonical Workflow V2 agent topology and adding safe upgrade behavior.
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 6 - Merge And Completion`
- Current milestone: close the install-and-compatibility slice with passing package proof and refreshed install docs
- Isolation mode: `single-thread fallback`; this slice followed the BotBrigade gate model in one thread because the current request did not explicitly ask for delegated helper lanes
- Execution packet: top-level `docs/execution/*.md` packet for this single local slice
- Worktree or branch: `codex/workflow-v2`
- Last updated: `2026-04-03`

## Tier Entry Rationale

Verified:
- This slice changed the install bridge, packaged helper topology, install manifest behavior, uninstall safety, and user-facing GitHub install guidance.
- The blast radius crossed package ownership, compatibility migration, and maintainer-facing upgrade safety.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | Task confirmed as `T2`. |
| Plan Acceptance | `passed` | Scope stayed on install and compatibility behavior instead of reopening workflow-core design. |
| Challenge | `passed` | `single-thread fallback` was recorded up front and the slice stayed narrow. |
| Architecture | `passed` | ADR-0008 records the canonical helper-topology and manifest-migration decision. |
| Execute Slice | `passed` | Install spec, packaged workflow fragment, package manager, package tests, and docs were updated in one coherent slice. |
| Prove And Review | `passed` | Package tests, workflow-integrity tests, workflow-enforcement tests, workflow scripts, and the full suite passed. |
| Merge And Completion | `passed` | Closeout docs, backlog, and rollout notes are refreshed. |

## Current Milestone

Verified:
- Fresh full installs now wire the canonical Workflow V2 helper names.
- Reinstall over older full installs now migrates obsolete helper files and config tables instead of leaving stale managed surfaces behind.
- The GitHub clone-and-install docs now match the shipped behavior again.

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Keep the repo-first model intact while fixing the full install bridge. | The trusted repo path is still canonical, but the full install path must stay coherent for GitHub users. | `accepted` | ADR-0008 |
| Install the canonical Workflow V2 helper names globally. | The shipped `AGENTS.md` and repo-local `.codex` surfaces already use those names. | `accepted` | ADR-0008 |
| Use manifest-aware migration instead of a hard break. | Older installs may already manage legacy helper names and config tables, and uninstall safety still matters. | `accepted` | ADR-0008 |

## Drift And Replan

- Current drift class: `minor`
- Trigger: the install bridge needed safe migration logic in addition to helper-name alignment
- Reopened gate: none
- Replan action: keep the implementation on install surfaces only and avoid expanding into a new packaging system

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: none

- Waiver ID: `WF-SINGLE-THREAD-2026-04-03`
  Gate: `Challenge`
  Why: the current request did not explicitly ask for delegated helper lanes, and the tool policy only allows spawned agents when the user explicitly asks for delegation
  Risk accepted: this slice relied on single-thread planning and review discipline, so confidence is slightly lower than a fully isolated helper-lane run

## Next Steps

1. Dogfood at least one real scheduled recurring audit before making automation defaults stronger.

## Resume Here

- Start with `docs/execution/plan.md`.
- Then inspect `package/install-spec.json`, `scripts/package_manager.py`, `README.md`, and `tests/test_package_manager.py`.
