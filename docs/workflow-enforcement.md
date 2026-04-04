# Workflow Enforcement

Workflow V2 now has a progressive enforcement layer.

The goal is simple:

- catch high-value workflow misses early
- keep the messages specific enough to fix fast
- avoid pretending hooks exist or behave the same everywhere

Use `python3 scripts/package_manager.py doctor` for repo workflow-kit health.

That command validates repo-level workflow surfaces.

It does not replace `preflight.sh` or `ship-check.sh` for a live task.

## Design Principles

- hooks are helpful, not magical
- repo scripts are the authoritative fallback
- waivers must be tracked, not implied
- `T0` stays light
- `T1` and `T2` get stricter in proportion to risk

## Three Control Paths

### 1. Hook path

Use [`.codex/hooks.json`](../.codex/hooks.json) when the current Codex build supports hooks.

Current official Codex guidance says hooks are still experimental. The same docs also say hook support is currently disabled on Windows, that repo and home hook files can both be active, that multiple matching hooks all run, and that today the command hooks only inspect Bash tool use.

That means the hook path is useful, but it is not enough on its own.

### 2. Fallback script path

Use these scripts directly in any environment:

```bash
./scripts/workflow/preflight.sh
./scripts/workflow/audit-workflow.sh
./scripts/workflow/commit-check.sh
./scripts/workflow/ship-check.sh
```

These scripts all call the same core guard:

```text
scripts/workflow/workflow_guard.py
```

### 3. Tracked waiver path

If a gate really must be bypassed, record the waiver in the active `working-memory.md`.

Use this shape:

```md
- Waiver:
  Waiver ID: WF-TEST-EVIDENCE
  Gate: `Gate 5 - Prove And Review`
  Why: the slice is docs-only and no behavior changed
  Risk accepted: a missing proof update could hide a stale claim
  Review by: next merge gate
```

The guard treats `Waiver ID: WF-...` as the shared waiver token across hooks, fallback scripts, reviews, and closeout.

## Active Packet Selection

The guard checks the current active packet like this:

1. If you pass `--task-id`, it uses `docs/execution/tasks/<task-id>/`.
2. Otherwise, if the current branch is `codex/<task-id>`, it uses `docs/execution/tasks/<task-id>/` even if that packet still needs to be created.
3. Otherwise, it falls back to the top-level `docs/execution/` packet.

That keeps task packets canonical for non-trivial work while preserving the top-level packet as a narrow compatibility fallback.

## Commands

### `preflight.sh`

Use before broad implementation on `T1` and `T2`.

What it checks:

- required `working-memory.md`
- required `plan.md`
- required plan sections for architecture triggers, ADR state, milestone continuation, and traceability
- `T2` ADR presence
- `T2` rollback, reversibility, and observability notes

What it does:

- blocks with a non-zero exit when required planning artifacts are missing or still look like templates

### `audit-workflow.sh`

Use during execution when you suspect the packet may be stale.

What it checks:

- stale or untouched execution packet during substantive work
- missing test evidence for behavior-sensitive changes
- missing ADRs for control-surface changes
- milestone continuation drift that is likely to block the next slice or final closeout if ignored

What it does:

- always exits cleanly
- prints warnings or advisory failures so the owner can fix drift before commit or ship

### `commit-check.sh`

Use before `git commit` for non-trivial work when hooks are not doing it for you.

What it checks:

- preflight requirements
- stale execution packet
- missing test evidence
- missing ADRs for control-surface changes
- missing milestone-continuation updates when the slice changed but the packet did not

What it does:

- `T1`: usually warns for stale packet or missing test evidence, but still blocks if the preflight itself fails
- `T2`: blocks on the same issues because the blast radius is higher and the next slice should not continue on stale proof

### `ship-check.sh`

Use before `git push`, `git merge`, PR creation, or final closeout.

What it checks:

- preflight requirements
- stale packet and missing proof
- final `review-report.md`
- final `test-report.md`
- rollout note for `T2`, plus a proportionate `T1` warning when maintainer-facing workflow or rollout surfaces changed
- `T2` ADR discipline
- merge or completion traceability between acceptance criteria and named evidence

What it does:

- blocks when the merge or completion gate is not honestly ready

## Rule IDs

These are the current guard rules.

| Rule ID | Meaning | Typical fix |
| --- | --- | --- |
| `WF-PLAN` | required planning artifacts are missing, stale, or still templated | refresh `working-memory.md` and `plan.md`, then rerun `preflight.sh` |
| `WF-PACKET-FRESHNESS` | substantive work changed, but the packet did not move with it | update the active packet in the same slice, record the drift rationale and milestone continuation decision, or record a tracked waiver |
| `WF-TEST-EVIDENCE` | behavior-sensitive work changed without updated test evidence | refresh `test-report.md` with commands, evidence, and gaps |
| `WF-ADR` | an ADR-required change has no ready decision record | add or update the ADR and keep the plan ADR path current |
| `WF-REVIEW` | final review evidence is missing | refresh `review-report.md` before ship or merge |
| `WF-RELEASE-HYGIENE` | final rollout or release hygiene is incomplete for work that changes maintainer-facing workflow or rollout surfaces | refresh `release-rollout-note.md` or record a waiver |

## Tier Behavior

| Tier | Preflight | Audit | Commit | Ship |
| --- | --- | --- | --- | --- |
| `T0` | lightweight, usually no blocker | advisory only | lightweight, usually no blocker | lightweight, usually no blocker |
| `T1` | blocks on missing `working-memory.md` or `plan.md` and on missing required plan sections | advisory | warns on stale packet or missing test evidence; blocks if preflight still fails | blocks on missing final review or test evidence, and warns when maintainer-facing workflow changes still lack release hygiene |
| `T2` | blocks on missing plan artifacts, ADR, or rollback notes | advisory output, but can surface blocking-grade issues | blocks on stale packet, missing test evidence, or missing ADRs | blocks on final review, tests, ADR discipline, release hygiene, and unresolved merge-trace gaps |

## Hook Behavior

The repo hook path currently does these jobs:

- `UserPromptSubmit`
  - reminds the owner to run preflight when the prompt looks non-trivial and the packet is not ready
- `PreToolUse`
  - denies Bash `git commit` when `commit-check.sh` would fail
  - denies Bash `git push`, `git merge`, or `gh pr create` when `ship-check.sh` would fail
  - points the owner at the matching fallback command and the first blocking artifact to refresh
- `Stop`
  - blocks thread stop when the packet says the task is in merge or completion but the ship gate still has blocking gaps

Why not do more?

- the current docs describe hooks as experimental
- the current docs say Windows support is disabled
- the current docs limit tool-command hook matching to Bash today
- repo hooks are only one layer because matching home hooks can also run in the same environment

So the hook path is a guardrail, not the whole workflow.

## Recommended Usage

### Canonical non-trivial slice

```bash
./scripts/workflow/preflight.sh --task-id <task-id>
./scripts/workflow/audit-workflow.sh --task-id <task-id>
./scripts/workflow/commit-check.sh --task-id <task-id>
./scripts/workflow/ship-check.sh --task-id <task-id>
```

### Worktree-backed task

```bash
./scripts/workflow/preflight.sh --task-id <task-id>
./scripts/workflow/audit-workflow.sh --task-id <task-id>
./scripts/workflow/commit-check.sh --task-id <task-id>
./scripts/workflow/ship-check.sh --task-id <task-id>
```

### Compatibility fallback on a non-task branch

```bash
./scripts/workflow/preflight.sh
./scripts/workflow/audit-workflow.sh
./scripts/workflow/commit-check.sh
./scripts/workflow/ship-check.sh
```

### Mixed human plus automation

- give the automation its own task ID, branch, worktree, and packet
- make it pass `preflight.sh` before broad implementation
- make it pass `ship-check.sh` before final push or PR creation
- do not let it share a human write lane on the same branch

## What Is Enforced Versus Advisory

### Enforced when practical

- missing required plan artifacts for `T1` and `T2`
- missing `T2` ADR or rollback notes before broad implementation
- missing milestone-continuation artifacts at the point where commit or ship checks need them
- missing final review and test evidence before ship
- missing `T2` rollout hygiene before ship

### Advisory by design

- stale-packet drift during active execution before commit or ship
- `T1` release-hygiene reminders for maintainer-facing workflow changes
- prompt-time reminders
- any hook-only signal in environments that do not support hooks

### Why the split exists

The system should be strict where the fix is clear and the risk is real.

It should stay advisory where the environment is inconsistent or where the check would create noise without enough confidence.

## References

- [Codex hooks](https://developers.openai.com/codex/hooks)
- [Codex config reference](https://developers.openai.com/codex/config-reference/#configtoml)
- [Codex app workflow](./codex-app-workflow.md)
- [Worktree protocol](./worktree-protocol.md)
- [Execution docs](./execution/README.md)
