# ADR-0003: Co-op Trunk Truth Mode

## Status

- Accepted

## Decision Type

- workflow-contract

## Owners

- Rollout owner: repo maintainer
- Rollback owner: repo maintainer
- Follow-up owner: Codex workflow owner

## Date

- 2026-04-08

## Context

The lean repo-first workflow already keeps task packets as the process truth for non-trivial work, but it did not yet give shared repos a portable way to keep local Git state, GitHub branch state, and deploy state aligned.

That gap matters most in co-op repos:

- more than one human may merge code
- more than one Codex instance may open or update branches
- local worktrees can become stale without looking obviously wrong
- shared deploys can drift onto non-trunk branches unless someone checks

Making heavy shared-state rules mandatory for every repo would overfit solo work. The workflow needs a lighter default and a stronger shared-repo mode.

## Decision

Add an optional repo-local collaboration profile in `.codex/workflow.toml`.

- `solo` stays the default
- `co-op` enables trunk-truth guardrails for shared repos

In `co-op` mode:

- the configured remote trunk branch is the durable code truth
- `preflight` enforces a clean start-of-session sync against the remote trunk
- `ship-check` enforces end-of-task reconciliation against the remote trunk
- `sync-check.sh start|end` provides a lightweight explicit audit for local, remote, and optional checked deploy state
- task packets keep the collaboration profile and designated trunk visible in `working-memory.md`

## Decision Record Discipline

- Exact decision recorded: shared repos can opt into trunk-truth enforcement without making solo repos heavier
- Owner keeping this ADR current: repo maintainer
- Linked execution artifacts: `docs/execution/tasks/co-op-truth-mode/plan.md`, `review-report.md`, and `release-rollout-note.md`

## Affected Surfaces

- `AGENTS.md`
- `.codex/workflow.toml`
- `.agents/skills/botbrigade/SKILL.md`
- `docs/workflow.md`
- `docs/task-packets.md`
- `docs/execution/templates/working-memory.md`
- `scripts/workflow/repo_kit.py`
- `scripts/workflow/setup-worktree.sh`
- `scripts/workflow/validate-worktree.sh`
- `scripts/workflow/workflow_guard.py`
- `scripts/workflow/sync-check.sh`
- `scripts/workflow/sync_check.py`
- tests covering repo bootstrap and workflow guards

## Tradeoffs

What gets better:

- shared repos can declare one code truth model instead of relying on memory
- start and end sync checks become part of the normal lane
- stale branches, dirty starts, and unreconciled task branches get caught earlier

What gets worse:

- co-op repos take on a little more ceremony
- deploy truth is only partially automatable in a portable way, so some checks still depend on explicit audit input

Rejected alternatives:

- force the stronger rules on every repo
- create a separate full workflow variant for shared repos
- treat local state or feature branches as equal truth sources

## Rollout And Rollback

- Rollout owner: repo maintainer
- Rollback owner: repo maintainer
- Rollback action: revert the workflow-contract change and remove the co-op profile fields and sync checks
- Reversibility limits: bootstrapped repos may keep their `.codex/workflow.toml` file, but the contract remains reversible through Git

## Observability And Stop Conditions

- Signals to watch: `preflight` or `ship-check` failures with `WF-SYNC-*`, repo-kit bootstrap output, and test coverage around co-op cases
- Stop condition: pause rollout if solo repos start failing normal bootstrap or if co-op repos cannot preserve their local workflow config across kit refreshes
- Expected failure modes: wrong trunk name, missing remote, dirty start, stale task branch, or a checked deploy still pointing outside trunk

## Compatibility And Migration

- What must stay stable: solo repos keep the lean default path and do not need GitHub truth enforcement
- Migration cost: shared repos must opt into `--collaboration co-op` or update `.codex/workflow.toml` intentionally

## Revisit Trigger

- Revisit this ADR if deploy-platform integrations become stable enough that Vercel or Render truth can be enforced directly rather than only through optional sync-audit inputs.
