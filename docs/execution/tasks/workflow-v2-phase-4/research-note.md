# Research Note

## Trigger And Question

- Task ID: `workflow-v2-phase-4`
- Trigger category: `major architecture decision`, `UX, DX, or operator-surface choice`, and `Codex capability or tooling behavior`
- Question: which current official Codex app behaviors around local environments, worktrees, handoff, actions, and automations should the repo's Phase 4 workflow contract describe
- Why this matters: Phase 4 is about Codex app operation itself, so stale claims about worktrees or local environments would weaken the repo's workflow guidance

## Sources Checked

| Source | Type | Checked on | Notes |
| --- | --- | --- | --- |
| `https://developers.openai.com/codex/app/local-environments/` | official | `2026-04-04` | Confirms local environments support setup scripts for worktrees, actions for common tasks, top-bar action buttons, integrated-terminal execution, and a generated config inside `.codex/`. |
| `https://developers.openai.com/codex/app/worktrees/#working-between-local-and-worktree` | official | `2026-04-04` | Confirms fresh worktree threads start detached HEAD by default, branch checkout exclusivity matters, and handoff moves work between Local and Worktree using Git operations. |
| `https://developers.openai.com/codex/app/automations/#managing-tasks` | official | `2026-04-04` | Confirms automations can run in Local or a dedicated background worktree, Local mode can modify files under active local edit, and background runs use the default sandbox settings. |
| `https://developers.openai.com/codex/config-reference/#configtoml` | official | `2026-04-04` | Confirms trusted repo `.codex/config.toml` remains the project-scoped Codex config surface. |
| Local repo docs and scripts under `docs/`, `.codex/`, and `scripts/workflow/` | local | `2026-04-04` | Show that most Phase 4 surfaces already exist, but the detached-head, handoff, action, and automation details are still thin. |

## Findings

Verified:
- Local-environment setup scripts run automatically when Codex creates a new worktree.
- Actions are a real Codex app feature, appear in the top bar, and run inside the integrated terminal.
- Fresh Codex worktree threads start in detached HEAD by default.
- Git only allows a branch to be checked out in one place at a time, so handoff and branch discipline need to say that plainly.
- Handoff uses Git operations, and files ignored by `.gitignore` do not move with the thread.
- Automations can run either in Local or in a dedicated background worktree.
- Local automation mode can modify files you are actively editing, while background automations inherit the default sandbox settings and carry more risk in full-access mode.

Inferred:
- The repo should document the settings and script wiring for local environments, but should not invent a checked-in local-environment config filename because the published docs still do not name a stable generated filename or schema.

## Plan Impact

- Plan change required: yes
- Sections to refresh in `plan.md`: accepted execution brief, success criteria, constraints and assumptions, architecture triggers, and validation strategy
- Validation or proof impact: the docs should cover detached HEAD, handoff-safe canonical memory, action buttons, and local versus background automation; script coverage should prove the combined task-packet bootstrap path

## ADR Impact

- ADR required or updated: likely update
- Path: `docs/adr/ADR-0004-worktree-protocol-bootstrap-and-handoff.md`
- Decision changed: the core decision stays the same, but the ADR should now record detached-head worktrees, ignored-file handoff limits, and the action-guidance caveat more explicitly

## Open Questions

Pending:
- No blocking external-doc question remains. The remaining choice is how much of the detached-head and action guidance should live in the protocol doc versus the practical Codex app doc.
