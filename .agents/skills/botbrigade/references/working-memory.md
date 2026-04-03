# Working Memory

Use a repo-local `.botbrigade/` folder for non-trivial tasks unless the repo already uses checked-in workflow docs or the user explicitly asks for checked-in artifacts.

## Default Location

- repo root: `.botbrigade/`
- if there is no repo root, current working directory: `.botbrigade/`

## Default Materialization

Create these files from [assets/working-memory](../assets/working-memory) when the task needs them:
- `prompt.md` for the raw request, execution brief, and early framing risks
- `plan.md`
- `status.md`
- `risk-register.md`
- `runbook.md`
- `code_review.md`
- `release-notes.md`
- `commit-story.md`

## Git Hygiene

- Do not add `.botbrigade/` to tracked files by default.
- If inside a Git repo, prefer appending `.botbrigade/` to `.git/info/exclude`.
- Only touch `.gitignore` or checked-in workflow docs when the repo already uses that pattern or the user asks.

## Writing Style

- Use `Verified:` for facts proven from repo evidence, docs, tests, or commands.
- Use `Inferred:` for best-effort reasoning that still might be wrong.
- Use `Pending:` for unanswered questions, blocked validations, or follow-up work.
- Keep artifacts short and current. Replace stale notes instead of letting them drift.

## Minimum Upkeep

- Update `prompt.md` at intake and whenever the accepted framing changes.
- Update `status.md` and `risk-register.md` at each milestone.
- Update `code_review.md` after each review gate.
- Update `release-notes.md` only when user-facing behavior, migrations, ops steps, or rollout risk changed.
- Update `commit-story.md` when the work spans more than one meaningful commit or when mixed concerns need an explicit explanation.
