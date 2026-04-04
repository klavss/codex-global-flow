# Worktree Protocol

Use this protocol for non-trivial work that needs isolation, resumability, or safe handoff inside the Codex app.

It is the repo’s Local versus Worktree versus Automation-on-Worktree control surface.

## Why This Exists

Worktrees are useful because they isolate code changes from your local checkout.

They do not protect you from workflow drift on their own.

This repo adds a simple operating rule on top:

- keep one writer per branch
- keep canonical task memory in tracked files
- bootstrap each worktree the same way
- make handoff survive even when `.botbrigade/` scratch is lost

Repo workflow-kit lifecycle is a separate surface:

- use `python3 scripts/package_manager.py init` when the repo workflow kit itself still needs bootstrap
- use `python3 scripts/package_manager.py doctor` when you want a repo-level health check
- use `python3 scripts/package_manager.py upgrade` when you are refreshing repo workflow surfaces from a newer checkout
- use `./scripts/workflow/init-task-packet.sh --task-id <task-id> ...` when you are starting a specific task packet

## Choose The Right Mode

| Mode | Use it when | Avoid it when |
| --- | --- | --- |
| `Local` | `T0`, or one narrow `T1` slice in a clean checkout with the same owner and no expected handoff | the task is broad, dirty local state would interfere, or you need background or parallel work |
| `Worktree` | `T1` or `T2` work needs isolation, a clean review story, a long pause, or a safe handoff | the task is truly tiny and easier to finish than to isolate |
| `Automation-on-Worktree` | a repeated or background task can write files, needs Git isolation, or should not touch your main checkout | the task is ad hoc, highly interactive, or too risky to let automation push forward without a human gate |

## Naming Conventions

Use one stable lower-case kebab-case task ID across the task.

Example task ID:

- `workflow-v2-worktree-ops`

Map it like this:

| Surface | Convention | Example |
| --- | --- | --- |
| Task ID | lower-case kebab-case, unique in the repo | `workflow-v2-worktree-ops` |
| Branch | `codex/<task-id>` | `codex/workflow-v2-worktree-ops` |
| Worktree directory | sibling `worktrees/<task-id>` folder or another clear dedicated path | `../worktrees/workflow-v2-worktree-ops` |
| Execution packet folder | `docs/execution/tasks/<task-id>/` | `docs/execution/tasks/workflow-v2-worktree-ops/` |

If the task ID is already taken, add a short suffix such as `-2` or a date suffix.

Fresh Codex worktree threads start in detached HEAD by default.

If you plan to keep working on the worktree instead of handing off immediately, use **Create branch here** and move onto `codex/<task-id>` before the task becomes long-lived.

## When A New Worktree Is Required

Open a new worktree when any of these are true:

- the task is `T2`
- the task changes workflow, install, config, migration, or other control surfaces
- you need to keep the local checkout clean for something else
- another non-trivial task is already active in the local checkout
- the task is likely to pause, hand off, or continue across multiple sessions
- a background automation may write files
- rollback clarity matters enough that you want one branch per task

For small `T0` work, stay local unless isolation is clearly cheaper than recovery.

## What Setup Runs Automatically

The Codex app supports local-environment setup scripts for new worktrees. In this repo, point that setup at:

```bash
./scripts/workflow/setup-worktree.sh
```

That script is intentionally safe and lightweight. It:

- checks the repo workflow-kit bootstrap requirements without assuming repo-specific tests
- ensures the tracked task-packet folder exists
- can also bootstrap and validate a named task packet once you know the task ID
- tells you the next commands to run

The official local-environments docs also say the generated local-environment config can live inside `.codex/` and be shared with the repo.

This repo does not check in a generated local-environment config file yet, because the published docs still do not name a stable generated filename or schema.

Because the app's setup script is static, task-specific packet creation is a second step:

```bash
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
```

If you already know the task ID, you can combine the bootstrap and structural validation steps:

```bash
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate
```

## Before Implementation Starts In A New Worktree

All of these must be true before broad implementation starts:

1. The repo is trusted so `.codex/config.toml` can load.
2. The worktree bootstrap script has run, either automatically through a local environment or manually.
3. The task has a stable task ID.
4. If the thread will stay on the worktree, use **Create branch here** and move off detached HEAD onto `codex/<task-id>`.
5. The execution packet exists at `docs/execution/tasks/<task-id>/`.
6. `working-memory.md` and `plan.md` in that packet are refreshed enough for a fresh agent to resume.
7. For `T2`, the ADR path and rollback or observability expectations are recorded before broad implementation starts.
8. The worktree passes the structural validation command:

```bash
./scripts/workflow/validate-worktree.sh --task-id <task-id>
```

9. The task packet passes the strict workflow preflight:

```bash
./scripts/workflow/preflight.sh --task-id <task-id>
```

## Canonical Memory Across Worktrees

For `T1` and `T2`, the canonical shared task memory is the task packet:

- `docs/execution/tasks/<task-id>/working-memory.md`
- `docs/execution/tasks/<task-id>/plan.md`
- `docs/execution/tasks/<task-id>/review-report.md`
- `docs/execution/tasks/<task-id>/test-report.md`
- `docs/execution/tasks/<task-id>/backlog.md`
- `docs/execution/tasks/<task-id>/release-rollout-note.md`

Use the top-level `docs/execution/*.md` packet only as a compatibility fallback on non-task branches when no task packet is active.

`.botbrigade/` remains optional scratch only. The bootstrap scripts do not create it.

Do not treat ignored scratch notes as handoff-safe.

Handoff uses Git operations, and `.gitignore` files do not move with the thread. That is one reason the packet stays canonical and `.botbrigade/` stays scratch-only.

## Handoff Protocol

Use handoff when:

- moving between local and worktree inside the Codex app
- pausing a task that someone else may resume
- compacting a long thread
- parking work for later while keeping the branch alive

Before handoff:

1. Refresh the task packet's `working-memory.md`.
2. Refresh the task packet's `plan.md` if scope, proof, or affected surfaces changed.
3. Record the current gate, milestone, drift class, blockers, waivers, and next step.
4. Record which validations already ran and which still need to happen.
5. Use `context_keeper` when available.

Handoff safety notes:

- Git only lets one checkout hold the same branch at a time.
- Files ignored by `.gitignore` do not move with the thread.
- If a worktree is still in detached HEAD, create the task branch before long-lived work stays there.

The next agent should be able to resume from the working tree plus the packet without reading the full thread.

## Avoid Parallel Write Collisions

Use these collision rules:

- one writer per branch
- one branch per worktree
- one task packet per active non-trivial task
- read-only helper lanes may inspect the same packet, but they do not become co-owners
- if two tasks would touch the same packet, split them or merge the plan before coding
- if two branches are likely to edit the same repo surface, stagger the write work instead of racing

When in doubt, isolate first and merge later.

## Close And Clean Up Safely

Before removing a worktree:

1. Finish Gate 6 or record an explicit hold.
2. Move deferred items into the task packet's `backlog.md`.
3. Refresh the final `review-report.md`, `test-report.md`, and rollout note if needed.
4. Make sure the branch state is intentional: committed, intentionally parked, or intentionally discarded.
5. Remove the linked worktree only after the branch no longer needs an isolated checkout.

Typical cleanup command after the task is truly done:

```bash
git worktree remove ../worktrees/<task-id>
```

## Fallback When Local Environments Are Missing

If the Codex app local environment is unavailable or incomplete:

1. Open the worktree anyway.
2. Run the bootstrap script manually:

```bash
./scripts/workflow/setup-worktree.sh
```

3. Initialize the task packet manually.
4. Run the validation script manually.
5. If the worktree still cannot run because it depends on local-only or ignored files, hand the thread off to `Local` instead of inventing hidden setup.

If worktrees themselves are unavailable, stay in `Local` mode, keep one owner, and still create a task packet for `T1` or `T2`. Use the top-level packet only as a compatibility fallback when no task packet is active.

## Validation Commands

Use these commands during bootstrap and closeout.

`./scripts/workflow/run-repo-tests.sh` is optional for freshly bootstrapped repos. It runs the repo's `tests/test_*.py` unittest suite when that surface exists, and reports a clean skip when the repo does not have a `tests/` directory yet.

```bash
./scripts/workflow/setup-worktree.sh
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
./scripts/workflow/validate-worktree.sh --task-id <task-id>
./scripts/workflow/preflight.sh --task-id <task-id>
./scripts/workflow/audit-workflow.sh --task-id <task-id>
./scripts/workflow/commit-check.sh --task-id <task-id>
./scripts/workflow/ship-check.sh --task-id <task-id>
./scripts/workflow/run-repo-tests.sh
```

## Recommended Codex App Actions

The official docs say actions are configured in the Codex app settings and stored somewhere inside `.codex/`, but the current docs do not publish the generated filename.

The same docs also say actions appear in the Codex app top bar and run inside the integrated terminal.

Because of that, this repo ships the action commands and scripts, not an invented config file format.

Recommended actions to add in the app:

- `Bootstrap Worktree`
  - `./scripts/workflow/setup-worktree.sh`
- `Bootstrap Task Packet`
  - `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate`
- `Init Task Packet`
  - `./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree`
- `Validate Worktree`
  - `./scripts/workflow/validate-worktree.sh --task-id <task-id>`
- `Workflow Preflight`
  - `./scripts/workflow/preflight.sh --task-id <task-id>`
- `Workflow Audit`
  - `./scripts/workflow/audit-workflow.sh --task-id <task-id>`
- `Workflow Ship Check`
  - `./scripts/workflow/ship-check.sh --task-id <task-id>`
- `Run Repo Tests`
  - `./scripts/workflow/run-repo-tests.sh`

The `Run Repo Tests` action is safe to keep even in a freshly bootstrapped repo because the helper now skips cleanly until a repo-local unittest surface exists.

## Mixed Local And Background Automation

Use this simple rule:

- interactive work stays with the owner in `Local` or `Worktree`
- background writing work gets its own worktree and branch
- background read-only audits can stay local if they do not change files
- local automation can modify files you are actively editing, so do not use it for background writing when isolation matters

For writing automations:

- give the automation its own task ID
- give it its own branch and worktree
- give it its own task packet
- make it pass `./scripts/workflow/preflight.sh --task-id <task-id>` before broad implementation and `./scripts/workflow/ship-check.sh --task-id <task-id>` before final push or PR creation
- do not let it share the active write lane with a human task on the same branch
- remember that background runs inherit the default sandbox settings, so full-access automation carries more risk than read-only or restricted modes

This keeps automation helpful without letting it quietly collide with active human work.
