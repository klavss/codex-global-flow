# V1 Target Matrix

## Supported In V1

- canonical `botbrigade` skill bundle in this repo
- companion skills: `botbrigade-plan`, `botbrigade-review`
- compatibility aliases: `bb-plan`, `bb-review`
- packaged global Codex assets under `package/codex-home/`
- managed install and uninstall
- generated `.github/copilot-instructions.md`
- generated path-specific `.github/instructions/*.instructions.md`
- local validation via `make validate`
- fake-home install and uninstall tests

## Explicitly Deferred

- CodeRabbit configuration
- GitHub Copilot review setup
- Sentry wiring
- OpenTelemetry wiring
- LaunchDarkly or Statsig setup
- Codex automation setup
- full cross-repo orchestration mode

## Why This Line Is Here

The point of v1 is to ship a trustworthy workflow package, not to pretend every future service is already configured.
