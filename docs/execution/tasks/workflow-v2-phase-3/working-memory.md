# Working Memory

Use this file as the live shared task snapshot.

Refresh it whenever the gate, milestone, decision, drift, blocker, waiver, or next steps change.

For branch-backed, worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work, keep the active copy in `docs/execution/tasks/<task-id>/`.

## Task Snapshot

- Task ID: `workflow-v2-phase-3`
- Task: Make Workflow V2 first-class in the Codex app and OpenAI coding-agent stack through repo-scoped config, helper agents, and coherent execution guidance.
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 6 - Merge And Completion`
- Current milestone: Phase 3 slice complete with passing workflow gates, passing targeted tests, and refreshed rollout notes
- Isolation mode: `single-thread fallback`
- Execution packet: `docs/execution/tasks/workflow-v2-phase-3/`
- Worktree or branch: `codex/workflow-v2-review`
- Last updated: `2026-04-04`

## Tier Entry Rationale

Verified:
- This slice changes workflow-control surfaces, helper topology guidance, bridge expectations, install validation, and maintainer-facing docs.
- The blast radius crosses architecture, migration, operator guidance, and proof surfaces, so `T2` is the correct tier.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `passed` | The slice is `T2` because it changes workflow, config, and compatibility surfaces. |
| Plan Acceptance | `passed` | The Phase 3 packet, proof path, and bridge decisions are explicit and preflight-ready. |
| Challenge | `passed` | The run used `single-thread fallback`, documented with waiver `WF-SINGLE-THREAD-2026-04-04`. |
| Architecture | `passed` | ADR-0003 remains the governing architecture note and was refreshed to reflect the repo-first versus bridge boundary. |
| Execute Slice | `passed` | `.codex`, bridge notes, docs, guard logic, and tests were updated as one coherent slice. |
| Prove And Review | `passed` | Integrity tests, package-manager tests, audit, commit, and ship checks passed after the packet refresh. |
| Merge And Completion | `passed` | Review, test, and rollout artifacts now match the final workflow-gate evidence. |

## Current Milestone

Verified:
- Repo `.codex/config.toml` is now explicitly the canonical trusted-clone Codex surface and includes schema guidance plus a larger project-doc byte budget.
- Repo helper roles are narrower and more explicit about what they do not own.
- `AGENTS.md`, `.codex/README.md`, `docs/codex-app-workflow.md`, `README.md`, and the bridge README now describe a clearer ownership split between repo policy, app wiring, detailed stage mapping, and the temporary bridge.
- The workflow guard now watches the actual bridge files that exist today instead of a stale `package/codex-home/AGENTS.md` path.

## Milestone Continuation

- Continue building on this milestone: `no`
- Why: the Phase 3 slice is complete; any further bridge simplification should be a later slice
- Required reopen before continuing: reopen architecture only if future dogfooding shows the bridge still needs deeper install-surface redesign

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Keep repo `.codex/` as the canonical trusted-clone Codex surface. | It is the repo-first path that current Codex docs support directly. | `accepted` | `docs/adr/ADR-0003-repo-scoped-codex-config-and-agent-topology.md` |
| Keep `.agents/skills/*` as the canonical skill authoring surface. | The skills are already repo-local and registered from `.codex/config.toml`. | `accepted` | `AGENTS.md`, `.agents/skills/botbrigade/**` |
| Keep `package/codex-home/*` only as a temporary compatibility bridge for older full installs. | Existing users still need a supported reinstall and uninstall path, but new authoring should stay repo-first. | `accepted` | `README.md`, `docs/codex-app-workflow.md`, `package/codex-home/README.md` |
| Keep helper roles narrow and mostly read-only, with one explicit optional write helper. | The workflow must not silently open a second owner lane. | `accepted` | `.codex/agents/*.toml` |

## Drift And Replan

- Current drift class: `none`
- Why this drift class fits: the implemented slice stayed within the requested Phase 3 surfaces and did not force a broader redesign
- Trigger: none
- Reopened gate: none
- Replan action: none

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: none

- Waiver:
  Waiver ID: `WF-SINGLE-THREAD-2026-04-04`
  Gate: `Gate 2 - Challenge`
  Why: this run cannot use spawned helper lanes unless the user explicitly asks for delegation, so clean-slate helper review is simulated in one thread
  Risk accepted: confidence is lower than a true isolated helper pass, so docs research, guard checks, and targeted tests need to be extra explicit
  Review by: final review gate

## Next Steps

1. Use the repo-scoped `.codex/` path as the default authoring surface for future Workflow V2 changes.
2. Keep bridge-only updates narrow and start from `package/codex-home/README.md` when the full global install path needs attention.
3. Revisit install-surface simplification only as a later task if dogfooding shows the bridge is still too heavy.

## Resume Here

- Start with: `docs/execution/tasks/workflow-v2-phase-3/plan.md`
- Then check: `docs/execution/tasks/workflow-v2-phase-3/test-report.md`, `docs/execution/tasks/workflow-v2-phase-3/review-report.md`, and `docs/execution/tasks/workflow-v2-phase-3/release-rollout-note.md`
