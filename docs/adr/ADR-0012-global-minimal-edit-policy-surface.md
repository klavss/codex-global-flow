# ADR-0012: Global Minimal-Edit Policy Surface

## Status

- Accepted

## Decision Type

- control-surface / workflow-contract

## Owners

- workflow owner

## Date

- 2026-04-05

## Context

- The current managed global Codex setup already has a portable global prompt surface at `package/codex-home/AGENTS.md`.
- The live `~/.codex/AGENTS.md` is installer-managed from that packaged source.
- The repo also has write-lane helper prompts for `implementation_worker` in both repo-scoped and packaged forms.
- A recurring quality issue has been observed: Codex too often rewrites or recreates a file for small edits instead of applying an in-place change.
- The desired rollout is prompt-only, not hook-based.
- Current official Codex hook docs say `PreToolUse` and `PostToolUse` currently intercept only `Bash`, so hooks are not a reliable enforcement point for patch-edit behavior.

## Decision

- Put the global minimal-edit policy in `package/codex-home/AGENTS.md`.
- Mirror the same policy intent into both `implementation_worker` prompt files so delegated writers get the same guidance.
- Keep root `AGENTS.md` unchanged because it is the repo-policy layer, not the portable managed-global layer.
- Do not add hook or config changes in this slice.
- Refresh the live managed home state through `scripts/package_manager.py install` instead of hand-editing `~/.codex/AGENTS.md`.

## Decision Record Discipline

- This ADR records where the global minimal-edit policy belongs and why prompt-only rollout is the chosen control surface.
- The workflow owner owns keeping this ADR current.
- The linked plan, review, test, and rollout artifacts for this slice should point back to this ADR.

## Affected Surfaces

- `package/codex-home/AGENTS.md`
- `.codex/agents/implementation_worker.toml`
- `package/codex-home/agents/implementation_worker.toml`
- `package/install-spec.json`
- `scripts/package_manager.py`
- `~/.codex/AGENTS.md` through the managed install path

## Tradeoffs

- Better:
  - the policy lives in the portable global layer that already owns managed `~/.codex/AGENTS.md`
  - the live home rollout stays on the supported installer path
  - the change is simple, low-noise, and easy to test
- Worse:
  - prompt guidance is still a soft control, not a hard enforcement boundary
  - future drift is still possible if the tests stop checking for the right markers
- Rejected alternatives:
  - add the policy to root `AGENTS.md`
  - use hooks to enforce the behavior now
  - use config-level prompt overrides instead of the managed AGENTS layer
  - hand-edit the live `~/.codex/AGENTS.md` directly

## Rollout And Rollback

- Rollout owner: workflow owner
- Rollback owner: workflow owner
- Rollback action: revert the prompt-surface edits, test changes, and this ADR together, then rerun the managed install from the reverted repo source if the live home state also needs rollback.
- Reversibility limits: source and installed state should move together; reverting only one side can leave the repo and the managed home setup out of sync.

## Observability And Stop Conditions

- Signals to watch:
  - targeted unittest output
  - install dry-run and live install output
  - `sed -n '1,220p' ~/.codex/AGENTS.md`
- Stop condition:
  - hold closeout if the live managed `~/.codex/AGENTS.md` does not show the new `## Editing Policy`, or if the tests no longer lock the prompt markers in place.
- Expected failure modes:
  - the policy is added only to repo files but not reflected in the live managed install
  - repo and packaged implementation-worker prompts drift apart
  - future edits remove the policy markers without test failures

## Compatibility And Migration

- Root `AGENTS.md` must stay the repo-policy layer.
- The portable global base must stay free of repo-specific workflow paths and task-packet rules.
- The live managed install still uses the existing package-manager install path; this ADR does not redesign install behavior or helper topology.

## Revisit Trigger

- Revisit this ADR if future Codex releases add hook coverage or another reliable enforcement path for patch-style edits, or if the portable global base stops being the managed source of truth for `~/.codex/AGENTS.md`.
