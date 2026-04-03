# Task Packets

Use this folder for worktree-backed, handoff-heavy, or parallel `T1` and `T2` work.

## When To Use A Task Packet

Prefer a task packet here when:

- the task runs in a worktree
- the task may hand off between sessions or owners
- the task may run in parallel with another non-trivial task
- a background automation can write files

For one active non-trivial local slice, the top-level `docs/execution/*.md` packet is still acceptable.

## Naming

Create one folder per task:

```text
docs/execution/tasks/<task-id>/
```

Use the same lower-case kebab-case task ID across:

- the branch: `codex/<task-id>`
- the worktree directory: `../worktrees/<task-id>`
- the packet folder: `docs/execution/tasks/<task-id>/`

## Packet Contents

Each packet should contain:

- `working-memory.md`
- `plan.md`
- `research-note.md` when a research trigger fires
- `review-report.md`
- `test-report.md`
- `backlog.md`
- `release-rollout-note.md`

## Fast Start

Create a packet with:

```bash
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
```

Then refresh:

- `working-memory.md`
- `plan.md`

The bootstrap command may pre-seed `research-note.md` for convenience.
That file only needs real content when a research trigger fires and the findings change the task.

before broad implementation starts.

Then run:

```bash
./scripts/workflow/preflight.sh --task-id <task-id>
```
