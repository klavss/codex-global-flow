# BotBrigade Isolation Protocol

Use this file when the goal is genuine fresh-angle review rather than same-thread role switching.

## Core Principle

A review is meaningfully fresh only if the reviewer does not inherit the entire working conversation and intermediate reasoning trail.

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
- mention the reduced confidence when it matters

## Preferred Execution Model

For non-trivial work:

- `Lead` stays in the main orchestration thread
- `Planner` may stay in the main thread after local reading
- `Plan Reviewer` should run in isolation
- `Builder` may work in the main implementation thread
- `Validator` may work in the main thread or a side helper
- `Reviewer` should run in isolation for meaningful slices when practical
- `Documenter` may work in the main thread or a side helper
- `Finaliser` should run in isolation

## Isolation By Mode

### Quick

Prefer isolated `Plan Reviewer` and `Finaliser`. Use single-thread fallback only when the surface is small enough that the cost of isolation would exceed the value.

### Standard

Prefer isolated `Plan Reviewer` and `Finaliser`. Use isolated `Reviewer` for major slices or when the changed area is framework-sensitive.

### High-Risk

Require isolated `Plan Reviewer`, isolated `Reviewer`, and isolated `Finaliser` whenever tooling allows it. If not possible, say so clearly and downgrade confidence.

## Artifact Rule

Never dump the entire thread into an isolated reviewer.

Give isolated reviewers the smallest packet that still lets them do the job:

- goal
- constraints
- relevant repo findings summary
- accepted artifact for their stage
- references to project docs
- references to current official external docs when needed

This keeps reviews fresh and prevents contamination by chat sludge.
