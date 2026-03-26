# Migration And Compatibility

Codex Global Flow keeps the `botbrigade` workflow name, but it simplifies the public role vocabulary.

## Role Mapping

| Legacy role | Public role | Command aliases kept |
| --- | --- | --- |
| `captain` | `Lead` | `lead`, `captain` |
| `planoor` | `Planner` | `planner`, `planoor` |
| `critique` | `Plan Reviewer` | `plan-review`, `plan-reviewer`, `critique` |
| `José` / `jose` | `Builder` | `builder`, `jose`, `José` |
| `tester` | `Validator` | `validator`, `tester` |
| `auditor` | `Reviewer` | `reviewer`, `auditor` |
| `recorder` | `Documenter` | `documenter`, `recorder` |
| `finaliser` | `Finaliser` | `finaliser` |

Docs and examples now use the public role names.

## Skill Mapping

| Current public skill | Compatibility alias |
| --- | --- |
| `botbrigade` | none |
| `botbrigade-plan` | `bb-plan` |
| `botbrigade-review` | `bb-review` |

## What Stayed The Same

- `botbrigade` is still the main skill command
- helper agent ids stay the same internally
- BotBrigade still uses one owner in the write lane
- fresh read-only planning and review helpers are still the default

## What Changed

- the repo is now the canonical public package
- public docs use plain role names
- install and uninstall are now part of the package
- global Codex assets are packaged in-repo
