# V1 Target Matrix

## Supported In V1

- Codex repo `AGENTS.md`
- repo `code_review.md`
- repo-local companion skills
- generated `.github/copilot-instructions.md`
- generated path-specific `.github/instructions/*.instructions.md`
- local validation via `make validate`

## Explicitly Deferred

- CodeRabbit configuration
- Copilot review setup in GitHub
- Sentry wiring
- OpenTelemetry exporter wiring
- LaunchDarkly or Statsig setup
- Codex automations setup
- full cross-repo orchestration mode

## Why This Line Is Here

The point of V1 is to prove the local operating model, not to simulate every future service.
