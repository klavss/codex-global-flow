# Workflow

This repo has one normal path for non-trivial work:

1. trust the repo so `.codex/config.toml` loads
2. start the task with `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate`
3. keep the task packet current under `docs/execution/tasks/<task-id>/`
4. use `preflight.sh`, real tests, and `ship-check.sh` as the proof gates

There is no global install path in this version.

## Tiers

- `T0`: small, reversible work
- `T1`: the default for multi-file, behavior, or tooling changes
- `T2`: workflow, config, architecture, migration, security, or other high-blast-radius work

## Trusted-Clone Use

Inside this repo, the main surfaces are:

- `AGENTS.md` for repo policy
- `.codex/config.toml`, `.codex/workflow.toml`, and `.codex/agents/*.toml` for repo-scoped Codex wiring
- `.agents/skills/botbrigade*` for the workflow skills
- `docs/task-packets.md` for the packet rules

If you only need a health check:

```bash
python3 scripts/workflow/repo_kit.py doctor
```

## Bootstrap Another Repo

Bootstrap the kit into another Git repo with:

```bash
python3 scripts/workflow/repo_kit.py init --repo /path/to/repo --source "$(pwd)"
```

That copies the repo workflow kit only. It does not create a live task packet.

For shared repos, enable the stronger truth model during bootstrap:

```bash
python3 scripts/workflow/repo_kit.py init --repo /path/to/repo --source "$(pwd)" --collaboration co-op
```

`solo` is still the default because many repos are single-operator. `co-op` is for repos where multiple people or multiple Codex instances can change code and GitHub trunk should stay the durable source of truth.

After bootstrap:

1. trust the target repo
2. run `python3 scripts/workflow/repo_kit.py doctor`
3. start the real task with `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate`

Use `init --overwrite` when you want to refresh an already-bootstrapped repo from a newer checkout.

`repo_kit.py init` always writes `.codex/workflow.toml`. In `auto` mode it still defaults to `solo`, but it will tell you when it detects a GitHub remote so you can opt into `co-op` on purpose.

## Task Start

This is the canonical non-trivial start command:

```bash
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate
```

What it does:

- checks the repo kit surfaces
- creates the task packet if it does not exist yet
- points you at the expected branch name `codex/<task-id>`
- optionally runs `validate-worktree.sh`

In repos where `.codex/workflow.toml` is set to `co-op`, also treat the configured remote trunk as the code truth:

- start the session with `./scripts/workflow/sync-check.sh start`
- reconcile with the latest remote trunk before PR updates or closeout
- finish the task with `./scripts/workflow/sync-check.sh end`
- stop and realign when local, remote, and checked deploy state disagree

If you already have the branch or worktree and only need the lower-level helper, `./scripts/workflow/init-task-packet.sh` still exists. It is not the default front door.

## Working Loop

For `T1` and `T2`:

1. refresh `working-memory.md` and `plan.md`
2. run the clean-slate challenge when helper lanes are available and record the outcome in `plan.md`
3. in `co-op` mode, run `./scripts/workflow/sync-check.sh start`
4. run `./scripts/workflow/preflight.sh --task-id <task-id>`
5. implement one meaningful slice
6. refresh `test-report.md` and `review-report.md`
7. repeat if the plan still holds
8. in `co-op` mode, rerun `./scripts/workflow/sync-check.sh end` before PR or closeout
9. finish with `./scripts/workflow/ship-check.sh --task-id <task-id>`

Reopen the plan when drift becomes `major`, proof no longer fits, or the work crosses into new boundaries.

## Review Lanes

Keep one owner in the write lane.

Use these read-only helper lanes when available:

- `planner`
- `clean_slate_reviewer`
- `architecture_reviewer`
- `code_reviewer`
- `qa_reviewer`
- `docs_researcher`
- `context_keeper`

If isolated review is not available, record `single-thread fallback` and the waiver in the packet.

Same-thread self-critique does not count as a clean-slate pass.

For `T2`, `preflight` expects the plan to say whether the clean-slate gate `passed` or was explicitly `waived`.

## Proof

Prefer the smallest proof that gives real confidence:

- unit tests for pure logic
- integration tests for boundaries
- end-to-end checks for critical flows

Research current docs when the answer may have changed. Prefer primary sources.

Before closing, make sure docs, ADRs, rollout notes, and tests still match the actual repo.

## Co-op Truth Mode

`co-op` mode is optional and is meant for shared repos, not every repo.

In `co-op` mode:

- the configured remote trunk branch is the only durable code truth
- deployable work should move through GitHub branches and PRs back into trunk
- `preflight` and `ship-check` also enforce start and end sync health against the remote trunk
- `sync-check.sh` can additionally flag checked deploys that still point at non-trunk branches or SHAs outside trunk

Temporary branch deploys are allowed only as explicit exceptions. Clean them up after merge.
