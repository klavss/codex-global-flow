# Working Memory

Use this file as the live shared task snapshot.

Refresh it whenever the gate, milestone, decision, drift, blocker, waiver, or next steps change.

For branch-backed, worktree-backed, handoff-heavy, automation-backed, or parallel non-trivial work, keep the active copy in `docs/execution/tasks/<task-id>/`.

## Task Snapshot

- Task ID: `global-minimal-edit-policy`
- Task: Roll out a portable global minimal-edit policy for Codex, keep write-lane helper prompts aligned, refresh the managed home install, and add tests that prevent drift.
- Tier: `T2`
- Owner: main Codex write lane
- Current gate: `Gate 6 - Merge And Completion`
- Current milestone: The prompt surfaces, tests, live reinstall, and closeout artifacts are complete and ship-check has passed.
- Isolation mode: `local`
- Execution packet: `docs/execution/tasks/global-minimal-edit-policy/`
- Worktree or branch: `codex/global-minimal-edit-policy`
- Last updated: `2026-04-05`

## Tier Entry Rationale

Verified:
- This slice changes installer-managed global prompt surfaces, write-lane helper prompts, and the package-manager-driven live home install path.
- The blast radius crosses workflow, install, and control-surface behavior, so `T2` fits better than `T1`.

## Gate Status

| Gate | Status | Notes |
| --- | --- | --- |
| Classify | `done` | Classified as `T2` because the slice changes global workflow control surfaces and the install path. |
| Plan Acceptance | `done` | The user provided the accepted implementation plan and rollout constraints. |
| Challenge | `done` | Single-thread fallback. Prior research already confirmed hooks cannot reliably enforce `apply_patch`. |
| Architecture | `done` | A narrow ADR records where this policy lives and why hooks/config stay out of scope. |
| Execute Slice | `done` | Packet, ADR, prompt edits, test updates, and live reinstall all landed in one focused slice. |
| Prove And Review | `done` | Targeted tests, live install checks, smoke test, audit, and ship-check all passed. |
| Merge And Completion | `done` | Review, test, and rollout artifacts are current and the repo ship gate passed. |

## Current Milestone

Verified:
- `package/codex-home/AGENTS.md` is the canonical portable global prompt surface and is installed to `~/.codex/AGENTS.md` through `package/install-spec.json`.
- The live `~/.codex/AGENTS.md` is currently a symlink into the managed install under `~/.local/share/codex-global-flow/repo/package/codex-home/AGENTS.md`.
- Both implementation-worker prompt files are currently identical, so the helper wording can stay synchronized with one mirrored edit.

## Milestone Continuation

- Continue building on this milestone: `no`
- Why: the slice is complete and ready to close without widening scope.
- Required reopen before continuing: reopen only if a future Codex release adds a stronger enforcement surface such as hook coverage for patch edits.

## Decisions

| Decision | Why | Status | ADR or Note |
| --- | --- | --- | --- |
| Keep the minimal-edit policy in the portable global base, not root `AGENTS.md`. | The policy should shape managed `~/.codex` behavior across repos without leaking repo-specific workflow rules into the global layer. | `accepted` | `docs/adr/ADR-0012-global-minimal-edit-policy-surface.md` |
| Keep this slice prompt-only. | Current Codex hooks only intercept `Bash`, not patch edits directly, so hooks would add noise without reliably enforcing the intended behavior. | `accepted` | `research-note.md` |
| Refresh the live home install through `scripts/package_manager.py install`, not by editing `~/.codex/AGENTS.md` directly. | The live file is installer-managed and should be updated from the source-of-truth package surface. | `accepted` | `plan.md` |

## Drift And Replan

- Current drift class: `none`
- Why this drift class fits: the final implementation stayed inside the accepted prompt-only rollout and matched the chosen live-install path.
- Trigger: n/a
- Reopened gate: n/a
- Replan action: n/a

## Blockers And Waivers

Pending:
- Blocker:
  Impact: none
  Next action: none

- Waiver:
  Waiver ID: WF-SINGLE-THREAD
  Gate: `Gate 5 - Prove And Review`
  Why: this run used single-thread fallback instead of a separate helper-review lane
  Risk accepted: fresh-eyes review pressure was lower than a fully helper-assisted run
  Review by: next workflow-control-surface slice

## Next Steps

1. Start a new Codex thread or restart Codex so future sessions load the refreshed global prompt base.
2. Reuse this packet and ADR if a future follow-up adds hook-based enforcement after Codex exposes a reliable interception point.
3. Otherwise treat this slice as complete.

## Resume Here

- Start with: `docs/execution/tasks/global-minimal-edit-policy/test-report.md` and `review-report.md`
- Then check: `docs/adr/ADR-0012-global-minimal-edit-policy-surface.md`, `package/codex-home/AGENTS.md`, and the two targeted test files
