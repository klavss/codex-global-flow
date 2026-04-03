# Codex App Workflow

This repo now treats the trusted-repo Codex path as the preferred way to run Workflow V2.

## Canonical Surfaces

- `AGENTS.md`
  - short repo policy and gate rules
- `.codex/config.toml`
  - repo-scoped Codex app wiring
- `.codex/agents/*.toml`
  - stage-specific custom agents
- `.codex/hooks.json`
  - first-class hook path when the Codex build supports hooks
- `.agents/skills/*`
  - BotBrigade skill entry points
- `docs/execution/*`
  - tracked shared task memory
- `docs/adr/*`
  - durable decisions
- `docs/worktree-protocol.md`
  - Local versus Worktree versus Automation-on-Worktree operations
- `docs/workflow-enforcement.md`
  - rule IDs, hook behavior, fallback checks, and waiver format
- `docs/workflow-research-and-retro.md`
  - research triggers, research-note rules, and workflow-retro discipline
- `docs/automation-recipes.md`
  - manual Codex app setup guidance and recurring audit prompts
- `scripts/workflow/*`
  - bootstrap, packet creation, validation, enforcement, and repo-test helpers

`package/codex-home/*` is still kept, but only as a temporary compatibility bridge for the older global install flow. It is not the source of truth for new workflow authoring.

## Preferred Setup In The Codex App

1. Open the repo root in the Codex app.
2. Trust the repo so `.codex/config.toml` loads.
3. Run `/status` or `/debug-config` if you want to confirm that the repo config is active.
4. Choose `Local`, `Worktree`, or `Automation-on-Worktree` using the rules in [`worktree-protocol.md`](worktree-protocol.md).
5. For `T1` and `T2`, refresh the tracked execution packet before broad implementation starts.
6. Run `./scripts/workflow/preflight.sh` before broad implementation starts. If hooks are supported, let them help, but do not rely on them as the only control path.
7. If a research trigger fires, update `plan.md` and create or refresh `research-note.md` only when the findings materially change the slice.

If the repo is untrusted, or your build does not expose multi-agent tools, use the same workflow in one thread and record `single-thread fallback` plus the reduced confidence.

## Operational Modes

| Mode | Best for | Canonical packet |
| --- | --- | --- |
| `Local` | `T0`, or one narrow `T1` slice in a clean checkout | top-level `docs/execution/*.md` is acceptable |
| `Worktree` | `T1` or `T2` that needs isolation, handoff, or cleaner review | `docs/execution/tasks/<task-id>/` |
| `Automation-on-Worktree` | background or repeated writing tasks | `docs/execution/tasks/<task-id>/` |

For the detailed rules, use [`worktree-protocol.md`](worktree-protocol.md).

## Naming Conventions

Use one stable lower-case kebab-case task ID.

Map it like this:

- branch: `codex/<task-id>`
- worktree path: `../worktrees/<task-id>`
- execution packet: `docs/execution/tasks/<task-id>/`

Example:

- task ID: `workflow-v2-worktree-ops`
- branch: `codex/workflow-v2-worktree-ops`
- packet: `docs/execution/tasks/workflow-v2-worktree-ops/`

## Bootstrap Flow For New Worktrees

The Codex app docs say local environments can run setup scripts automatically for new worktrees.

In this repo, use:

```bash
./scripts/workflow/setup-worktree.sh
```

Then create the task packet:

```bash
./scripts/workflow/init-task-packet.sh --task-id <task-id> --tier T1 --mode worktree
```

Then validate it:

```bash
./scripts/workflow/validate-worktree.sh --task-id <task-id>
```

Then run the strict pre-implementation check:

```bash
./scripts/workflow/preflight.sh --task-id <task-id>
```

If local environments are unavailable, run those commands manually.

## Progressive Enforcement

This repo uses two enforcement paths:

- hook path
  - `.codex/hooks.json` when hooks are supported in the current Codex build
- fallback path
  - repo scripts that run the same core workflow guard logic

Use these commands directly whenever hooks are missing, disabled, or not trusted yet:

```bash
./scripts/workflow/preflight.sh
./scripts/workflow/audit-workflow.sh
./scripts/workflow/commit-check.sh
./scripts/workflow/ship-check.sh
```

Record bypasses in the active `working-memory.md` with:

- `Waiver ID: WF-...`
- `Gate:`
- `Why:`
- `Risk accepted:`

## Stage Mapping

| Gate | Owner action | Recommended custom agents | Helpful app commands | Required tracked artifacts | Enforcement focus |
| --- | --- | --- | --- | --- | --- |
| `Gate 0 - Classify` | Pick `T0`, `T1`, or `T2`, name the owner, and decide whether a worktree is needed. | `context_keeper` only when resuming a stale task. | `/status`, `/mention` | `working-memory.md` for `T1` and `T2` | advisory hook reminder |
| `Gate 1 - Plan Acceptance` | Write the accepted execution brief, proof path, milestones, ADR path, and research triggers. | `planner` when you want a second planning lane without opening a second write lane. | `/plan`, `/mention` | `plan.md`, `working-memory.md` | `preflight.sh` |
| `Gate 2 - Challenge` | Pressure-test the framing before implementation locks in, and run current-source checks when a trigger fires. | `clean_slate_reviewer`, `qa_reviewer`, `docs_researcher` when facts may have changed. | `/agent`, `/plan` | `review-report.md` plus `research-note.md` when needed | `audit-workflow.sh` if the packet or review trail looks stale |
| `Gate 3 - Architecture` | Make boundary, compatibility, migration, rollback, and observability decisions explicit. | `architecture_reviewer` | `/agent`, `/mention` | ADR under `docs/adr/`, plan updates | ADR check in `preflight.sh`, `commit-check.sh`, and `ship-check.sh` |
| `Gate 4 - Execute Slice` | Implement one meaningful slice and record drift. | Stay in the owner lane by default. Use `implementation_worker` only for a clearly bounded delegated slice. | `/diff` | `working-memory.md` | `audit-workflow.sh` for stale packet detection |
| `Gate 5 - Prove And Review` | Validate the slice before piling more work on top. | `qa_reviewer`, `code_reviewer`, `docs_researcher` when external assumptions changed. | `/review`, `/diff`, `/agent` | `test-report.md`, `review-report.md` | commit gate warns or blocks when proof is missing |
| `Gate 6 - Merge And Completion` | Close the acceptance-to-evidence loop, capture retro signals, and decide whether the work should merge or hold. | `code_reviewer` for final blockers, `workflow_steward` after closeout if the task exposed process debt. | `/review`, `/compact`, `/resume` | `review-report.md`, `test-report.md`, rollout note when needed | `ship-check.sh` or hook deny |

When the task is worktree-backed, use the matching files from `docs/execution/tasks/<task-id>/`.

## Agent Intent

- `planner`
  - Gate 1 helper for shaping a resumable plan
- `clean_slate_reviewer`
  - Gate 2 fresh-angle challenge
- `architecture_reviewer`
  - Gate 3 boundary and control-surface reviewer
- `implementation_worker`
  - optional delegated write lane for one bounded slice
- `code_reviewer`
  - Gate 5 and Gate 6 code and merge review
- `qa_reviewer`
  - validation and failure-surface reviewer
- `docs_researcher`
  - current-doc verification lane
- `context_keeper`
  - handoff, resume, and stale-artifact checker
- `workflow_steward`
  - post-task workflow improvement lane

## Research And Recurring Audits

Use the research trigger catalog in [`workflow-research-and-retro.md`](workflow-research-and-retro.md) when the task touches framework choice, architecture, performance, security, migration, testing strategy uncertainty, operator-facing behavior, or other evolving surfaces.

Use [`automation-recipes.md`](automation-recipes.md) when:

- the manual workflow is already stable
- the task is a repeated audit instead of a new design problem
- you can keep the first version read-only or safely isolated in a worktree

## Recommended App Actions

The official docs say actions are configured in the app settings and stored inside `.codex/`, but the current published docs do not name the generated filename.

This repo therefore ships the action scripts and commands, not a guessed config file.

Recommended actions:

- `Bootstrap Worktree`
  - `./scripts/workflow/setup-worktree.sh`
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

## Practical Notes

- Keep one owner in the write lane.
- Use `context_keeper` before a long pause, handoff, or `/compact` so the next agent can restart cleanly.
- In workspace-write mode, `.codex/` and `.agents/` may be treated as protected paths. That is useful for normal implementation work because it keeps workflow-control surfaces from being changed accidentally.
- Use a separate worktree for broad `T2` work, long-running handoff work, or background writing automation.
- Keep `.botbrigade/` scratch-only. If a note matters later, move it into tracked docs immediately.

## Compatibility Notes

- `.agents/skills/*` stays as the canonical skill bundle and is now registered in `.codex/config.toml` so the skills are available in a trusted clone without a global install.
- `package/codex-home/*` stays in place for current global-install users, but it is now documented as a compatibility bridge.
- The bridge now installs the canonical Workflow V2 helper names and migrates older full installs on reinstall. The repo-local `.codex/` surface still stays the source of truth for new workflow authoring.
