# Task Packets

Use this folder for the active packet on branch-backed, worktree-backed, handoff-heavy, automation-backed, or parallel `T1` and `T2` work.

This is the default active packet on `codex/<task-id>` branches, and it is the packet the workflow guard treats as canonical there.

The top-level `docs/execution/*.md` packet is the compatibility local mode for one narrow non-trivial slice when no task packet is active.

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

Each packet is bootstrapped with:

- `working-memory.md`
- `plan.md`
- `research-note.md`
- `review-report.md`
- `test-report.md`
- `backlog.md`
- `release-rollout-note.md`

`research-note.md` is copied up front so the packet is structurally complete. It only needs real content when a research trigger fires and the findings change the task.

## Fast Start

If you already know the task ID, the shortest bootstrap path is:

```bash
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1 --mode worktree --validate
```

You can also create a packet directly with:

```bash
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
```

Fresh Codex worktree threads start in detached HEAD by default.

If the task will stay on the worktree, use **Create branch here** and move onto `codex/<task-id>` before broad implementation starts.

Before broad implementation starts, refresh:

- `working-memory.md`
- `plan.md`
- `research-note.md` only when a research trigger changes the plan or ADR path
- the ADR under `docs/adr/` when the task is `T2` or otherwise triggers ADR rules

Then run:

```bash
./scripts/workflow/validate-worktree.sh --task-id <task-id>
./scripts/workflow/preflight.sh --task-id <task-id>
```
