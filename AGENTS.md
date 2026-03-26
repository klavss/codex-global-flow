Use beginner-friendly language. Explain tradeoffs clearly and keep examples short.

This repo is the canonical public source for the Codex Global Flow package.
Inside that package, BotBrigade is the main mission workflow.

For non-trivial work in this repo:

- use `$botbrigade` by default
- keep one owner in the write lane
- use read-only helper agents at planning and review gates when the environment permits
- keep the public docs, package assets, install scripts, and tests aligned
- keep the repo public-safe: no personal absolute paths, no local-only assumptions, no fake external integrations
- cite [workflow/overview.md](workflow/overview.md) when workflow structure matters
- cite [code_review.md](code_review.md) for review behavior

If you change install surfaces:

- update [package/install-spec.json](package/install-spec.json)
- update [scripts/package_manager.py](scripts/package_manager.py)
- update fake-home integration tests

Do not claim that a published one-line install URL exists until the repo is actually published and the docs contain the real URL.
