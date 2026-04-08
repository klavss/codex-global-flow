# Codex Global Flow

Repo-first workflow kit for non-trivial Codex work.

There is no global installer in this version. Trust this repo, or bootstrap the kit into another repo.

## Use This Repo

1. Trust the repo so `.codex/config.toml` loads.
2. Read [`docs/workflow.md`](docs/workflow.md) for the operator guide.
3. Read [`docs/task-packets.md`](docs/task-packets.md) for the packet model.
4. Start non-trivial work here:

```bash
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate
```

If you just want to health-check this repo:

```bash
python3 scripts/workflow/repo_kit.py doctor
```

## Bootstrap Another Repo

From this checkout:

```bash
python3 scripts/workflow/repo_kit.py init --repo /path/to/repo --source "$(pwd)"
```

Then trust the target repo and use the same task-start command there:

```bash
./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate
```

Use `init --overwrite` when you want to refresh an already-bootstrapped repo from a newer checkout.

## What Survives

- one quickstart
- one repo policy file: `AGENTS.md`
- one operator guide: [`docs/workflow.md`](docs/workflow.md)
- one packet guide: [`docs/task-packets.md`](docs/task-packets.md)
- one execution-memory model: `docs/execution/tasks/<task-id>/`
- one repo bootstrap tool: `python3 scripts/workflow/repo_kit.py init|doctor`
- one non-trivial task-start path: `./scripts/workflow/setup-worktree.sh --task-id <task-id> --tier T1|T2 --validate`
