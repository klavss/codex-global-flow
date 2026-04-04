# BotBrigade Isolation Protocol

Use this file when the goal is genuine fresh-angle review rather than same-thread role switching.

## Core Principle

A review is meaningfully fresh only if the reviewer does not inherit the full working conversation and intermediate reasoning trail.

Changing labels inside one thread is useful for discipline, but it is not the same thing as isolated review.

## Fresh Review Counts Only If

At least one of these is true:

- the reviewer is a spawned helper with its own context
- the reviewer runs in a forked thread
- the reviewer runs in a fresh thread with a minimal packet

And all of these are true:

- the reviewer receives only the needed artifact packet
- the reviewer does not inherit the full implementation chatter
- the reviewer is not asked to defend earlier reasoning it never needed

## Single-Thread Fallback

If isolation is unavailable, `Lead` must say that the run is in `single-thread fallback`.

In single-thread fallback:

- keep the same gates
- keep the same role boundaries
- do not pretend the review independence is equal to isolated review
- record the waiver and reduced confidence when it matters

## Isolation By Tier

### T0

Prefer isolation when it is cheap, but same-thread review is acceptable if the surface is truly small and low-risk.

### T1

Clean-slate review is required when isolated helpers are available.

At minimum:

- challenge helpers should be isolated
- final review should be isolated
- milestone review should be isolated when the slice meaningfully changes behavior or tooling

### T2

Require isolated challenge, architecture, review, and final closeout whenever tooling allows it.

If that is not possible:

- say so clearly
- record the waiver
- downgrade confidence

## Artifact Rule

Never dump the entire thread into an isolated reviewer.

Give isolated reviewers the smallest packet that still lets them do the job:

- goal
- constraints
- accepted artifact for their stage
- task packet path when the task uses `docs/execution/tasks/<task-id>/`
- relevant repo findings
- references to project docs
- references to current official external docs when needed
