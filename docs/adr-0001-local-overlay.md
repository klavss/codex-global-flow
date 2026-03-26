# ADR 0001: Local Overlay On Top Of Upstream BotBrigade

## Status

Accepted

## Decision

This repo is an overlay, not a fork.

Upstream BotBrigade in `/Users/klavss/.agents/skills/botbrigade` remains the source of truth for the main protocol.
This repo adds local guidance that is useful across many repos but does not belong in upstream until it has been dogfooded.

## Why

- The upstream protocol is already strong.
- We want stronger readiness, review, observability, and rollout discipline without splitting the core protocol in two.
- A local overlay lets us test ideas before deciding which ones deserve promotion upstream.

## Consequences

- New docs in this repo must say whether they are `overlay`, `draft`, or `future`.
- Draft contracts and generated instructions must not be described as permanent standards.
- If a local rule proves broadly useful, it can later be proposed upstream.
