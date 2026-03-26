# Draft Packet Envelopes

These packet contracts are `draft v0` companion summaries.

They are here to make handoffs less fuzzy while this control repo is being dogfooded.
They are not final standards yet, and they do not replace upstream BotBrigade artifact requirements.

## Why Drafts

- we want structure now
- we do not want to pretend the shapes are finished
- we can tighten them after a few real runs
- we want a concise summary layer without stripping out upstream-required detail

## Current Packets

- `plan.packet.v0.schema.json`
- `review.packet.v0.schema.json`
- `test.packet.v0.schema.json`
- `final.packet.v0.schema.json`

Examples live in `workflow/contracts/examples/`.
Invalid fixtures for tests live in `tests/fixtures/invalid/`.
Supported validation behavior is documented in `workflow/contracts/json-schema-subset.md`.
