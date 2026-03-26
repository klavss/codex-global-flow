Use beginner-friendly language. Explain tradeoffs clearly and keep examples short.

This repo is a local overlay for the upstream BotBrigade skill at `/Users/klavss/.agents/skills/botbrigade`.
Do not fork or silently replace upstream BotBrigade behavior. Treat upstream BotBrigade as the source of truth for:

- core role definitions
- core gate sequence
- write-lane ownership
- fresh review-lane expectations

This repo adds local overlay behavior for:

- `Ready` intake checks before serious work starts
- high-risk planning prompts for safety, observability, and rollout
- review consistency via `code_review.md`
- draft structured packet envelopes under `workflow/contracts/`
- GitHub instruction generation from shared fragments

For non-trivial work in this repo:

- use `$botbrigade` by default
- keep one owner in the write lane
- use read-only helper agents at planning and review gates when the environment permits
- cite `workflow/overview.md` when local overlay rules matter
- cite `code_review.md` for review behavior

When guidance conflicts:

1. Upstream BotBrigade core protocol wins.
2. This repo's overlay docs refine local behavior.
3. Generated GitHub instruction files are downstream outputs, not the primary source.

Do not claim that external services are configured unless the repo contains verified integration steps and successful validation evidence.
