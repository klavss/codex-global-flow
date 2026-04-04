# ADR-0002: Tiered Workflow, Gate Hardening, and Governance Roles

## Status

- Accepted

## Owners

- Workflow owner for rollout and follow-up
- Lead owns the live task decision path

## Context

- Phase 1 made tracked execution docs canonical, but the live workflow contract still had competing tier names, gate models, and role definitions.
- The repo needed one coherent workflow model that scales with task risk without over-engineering trivial work.
- The repo also needed explicit rules for clean-slate review, drift handling, ADR triggers, rollback, observability, and merge or completion evidence.

## Decision

- Use one canonical tier vocabulary: `T0`, `T1`, and `T2`.
- Classify tiers with these lenses: complexity, risk, ambiguity, blast radius, reversibility, and sensitivity.
- Use one canonical gate chain: `Classify`, `Plan Acceptance`, `Challenge`, `Architecture` when triggered, `Execute Slice`, `Prove And Review`, and `Merge And Completion`.
- Add an explicit `architecture_reviewer` helper for boundary, workflow, install, migration, and control-surface changes.
- Add an explicit `workflow steward` role as a continuous-improvement lane after the task, not as a second owner during the task.
- Make the lead the final in-flight decider. Helpers critique, review, and challenge, but they do not replace the one-owner write lane.
- Require clean-slate review when isolated helpers are available, and require an explicit waiver plus reduced-confidence note when they are not.
- Require drift classification as `none`, `minor`, or `major`, plus an explicit milestone continuation decision before another meaningful slice continues.
- Require acceptance-to-evidence traceability in the plan, test report, and review or closeout packet.
- Require ADR status, decision ownership, and decision-record discipline for architecture, dependency, control-surface, migration, workflow-contract, and helper-topology decisions.
- Require rollback, reversibility, observability, stop-condition, and expected-failure-mode notes for `T2`.

## Tradeoffs

- What gets better?
  - The workflow contract is easier to follow because skills, docs, templates, and packaged helper config now use the same model.
  - Higher-risk work gets stronger planning, boundary review, and closeout proof.
  - Clean-slate review, fallback behavior, reopen rules, and milestone continuation are explicit instead of implied.
- What gets worse?
  - The repo now has a clear breaking change from `Quick / Standard / High-Risk` to `T0 / T1 / T2`.
  - `T1` and `T2` require more up-front documentation discipline than the older, looser flow.
  - `T2` now has a stronger pre-implementation burden because ADRs, rollback ownership, and observability signals must be real before broad implementation starts.
- What alternatives were rejected?
  - Keeping three overlapping tier taxonomies.
  - Making `workflow steward` part of the live task critical path.
  - Requiring architecture review in docs without shipping helper-agent support for it in the full package.
  - Treating drift as a vague note instead of a decision that can reopen gates and stop the next slice.

## Rollout And Rollback

- Update the shipped workflow contract, execution templates, packaged helper config, install spec, and contract tests in the same slice.
- Keep legacy tier names only as an explicit mapping note during migration.
- For `T2`, record rollback owner, rollback action, reversibility limits, observability signals, stop conditions, and expected failure modes before broad implementation starts.
- If the new workflow proves too heavy in practice, relax gate strictness through a later ADR instead of letting the contract drift silently.

## Compatibility And Migration

- What must stay stable?
  - One-owner write lane.
  - Scratch-only `.botbrigade/`.
  - Repo-first tracked execution docs.
- What migration or compatibility cost does this create?
  - Existing users must learn the new `T0 / T1 / T2` terms.
  - Full-install packaging now includes `architecture_reviewer`.
  - `workflow steward` is documented as a governance role, but it is not a packaged live-task helper.
  - Existing plans, review notes, and tests need stronger traceability and milestone-continuation fields to match the stricter gate model.

## Revisit Trigger

- Revisit this ADR if the tier boundaries prove confusing in practice, if the merge and completion gate creates friction without improving outcomes, or if future workflow automation changes how helper lanes are provisioned.
