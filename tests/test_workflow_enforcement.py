from __future__ import annotations

import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


class WorkflowEnforcementTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]
        self.guard = self.root / "scripts" / "workflow" / "workflow_guard.py"

    def run_guard(self, repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.guard), *args, "--repo-root", str(repo_root)],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def write_text(self, root: Path, relative_path: str, content: str) -> None:
        path = root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).strip() + "\n", encoding="utf-8")

    def write_ready_packet(
        self,
        root: Path,
        *,
        tier: str,
        task_id: str = "demo-task",
        packet_rel: str = "docs/execution",
        include_review: bool = False,
        include_test: bool = False,
        include_release: bool = False,
        adr_ready: bool = False,
        include_research_note: bool = True,
        include_t2_rollback_notes: bool = True,
    ) -> None:
        packet_dir = root / packet_rel
        packet_dir.mkdir(parents=True, exist_ok=True)

        self.write_text(
            root,
            f"{packet_rel}/working-memory.md",
            f"""
            # Working Memory

            ## Task Snapshot

            - Task ID: `{task_id}`
            - Task: Example task
            - Tier: `{tier}`
            - Owner: main Codex write lane
            - Current gate: `Gate 4 - Execute Slice`
            - Current milestone: first slice
            - Isolation mode: local
            - Execution packet: `{packet_rel}`
            - Worktree or branch: `codex/{task_id}`
            - Last updated: `2026-04-03`

            ## Tier Entry Rationale

            Verified:
            - This is a real packet.

            ## Gate Status

            | Gate | Status | Notes |
            | --- | --- | --- |
            | Classify | `passed` | ready |

            ## Current Milestone

            Verified:
            - The packet is ready.

            ## Decisions

            | Decision | Why | Status | ADR or Note |
            | --- | --- | --- | --- |
            | keep packet current | resumability matters | `accepted` | `docs/adr/ADR-0001.md` |

            ## Drift And Replan

            - Current drift class: `none`
            - Trigger: none
            - Reopened gate: none
            - Replan action: none

            ## Blockers And Waivers

            Pending:
            - Blocker:
              Impact: none
              Next action: none

            ## Next Steps

            1. Keep going.
            2. Validate.
            3. Close.

            ## Resume Here

            - Start with: packet
            - Then check: plan
            """,
        )

        if adr_ready:
            adr_lines = [
                "- ADR required: yes",
                "- Why: control-surface decision",
                "- Path: `docs/adr/ADR-9000-demo.md`",
            ]
        else:
            adr_lines = [
                "- ADR required: no",
                "- Why: none",
                "- Path:",
            ]
        adr_block = "\n".join(adr_lines)
        if include_t2_rollback_notes:
            rollback_block = "\n".join(
                [
                    "Verified:",
                    "- Roll back by reverting the slice.",
                    "- Stop when evidence drifts.",
                    "- Observe the packet, review report, and test report.",
                ]
            )
        else:
            rollback_block = "\n".join(
                [
                    "Verified:",
                    "- Record rollback path, stop condition, and required signals when relevant.",
                ]
            )

        plan_text = "\n".join(
            [
                "# Plan",
                "",
                "## Objective",
                "",
                "Verified:",
                "- Build the slice.",
                "",
                "## Tier And Entry Check",
                "",
                f"- Task ID: `{task_id}`",
                f"- Selected tier: `{tier}`",
                "- Why this tier: non-trivial",
                "- Why a lower tier is not enough: shared workflow surface",
                "- Owner: main Codex write lane",
                "- Isolation expectation: one owner",
                f"- Execution packet: `{packet_rel}`",
                "",
                "## Accepted Execution Brief",
                "",
                "Verified:",
                "- Implement the accepted slice.",
                "",
                "## Plan Acceptance Criteria",
                "",
                "- Resumable from the working tree and this plan alone.",
                "",
                "## Success Criteria",
                "",
                "| Acceptance criterion | Planned evidence | Evidence owner | Status |",
                "| --- | --- | --- | --- |",
                "| packet stays coherent | reports | owner | `ready` |",
                "",
                "## Constraints And Assumptions",
                "",
                "Verified:",
                "- Keep the packet current.",
                "",
                "Inferred:",
                "- none",
                "",
                "## Non-Goals",
                "",
                "- none",
                "",
                "## Research Triggers",
                "",
                "| Trigger | Source to check | Owner | Status |",
                "| --- | --- | --- | --- |",
                "| none | none | owner | `done` |",
                "",
                "## ADR And Architecture Decision Record",
                "",
                adr_block,
                "",
                "## Rollback, Reversibility, And Observability",
                "",
                rollback_block,
                "",
                "## Affected Surfaces",
                "",
                "- scripts",
                "",
                "## Milestones And Review Loops",
                "",
                "1. [x] First meaningful slice.",
                "2. [ ] Prove and review the slice before continuing.",
                "",
                "## Codex App Routing",
                "",
                "- Owner lane: main thread",
                "- Recommended repo `.codex` helpers: `planner`",
                "- Useful slash commands: `/plan`",
                f"- Suggested branch: `codex/{task_id}`",
                f"- Suggested worktree: `../worktrees/{task_id}`",
                "- Handoff or resume note: start here",
                "",
                "## Validation Strategy",
                "",
                "- Use the repo checks.",
                "",
                "## Docs, Rollout, And Deferred Impact",
                "",
                "- Keep reports updated.",
                "",
                "## Resume Guide",
                "",
                "- Resume from the plan and working tree.",
            ]
        )

        self.write_text(root, f"{packet_rel}/plan.md", plan_text)

        if include_research_note:
            self.write_text(
                root,
                f"{packet_rel}/research-note.md",
                f"""
                # Research Note

                ## Trigger And Question

                - Task ID: `{task_id}`
                - Trigger category: none
                - Question: none
                - Why this matters: none

                ## Sources Checked

                | Source | Type | Checked on | Notes |
                | --- | --- | --- | --- |
                | local repo | local | `2026-04-03` | no-op |

                ## Findings

                Verified:
                - No change.

                Inferred:
                - none

                ## Plan Impact

                - Plan change required: no
                - Sections to refresh in `plan.md`: none
                - Validation or proof impact: none

                ## ADR Impact

                - ADR required or updated: no
                - Path:
                - Decision changed: no

                ## Open Questions

                Pending:
                - none
                """,
            )

        if adr_ready:
            self.write_text(
                root,
                "docs/adr/ADR-9000-demo.md",
                """
                # ADR-9000

                Accepted demo ADR.
                """,
            )

        if include_review:
            self.write_text(
                root,
                f"{packet_rel}/review-report.md",
                f"""
                # Review Report

                ## Packet Context

                - Task ID: `{task_id}`
                - Execution packet: `{packet_rel}`
                - Branch or worktree: `codex/{task_id}`

                ## Scope

                Verified:
                - Reviewed the slice.

                ## Isolation And Review Mode

                - Review mode: isolated helper
                - Reviewer lane: code_reviewer
                - Confidence effect: strong

                ## Review Lenses

                - correctness

                ## Findings

                | Severity | Area | Evidence | Why it matters | Owner | Status |
                | --- | --- | --- | --- | --- | --- |
                | `note` | packet | ready | review done | owner | `resolved` |

                ## Milestone Decision

                - Safe to build on: yes
                - Drift class seen: `none`
                - Reopened gate: none

                ## Merge Or Completion Gate

                - Recommendation: `ship`
                - Acceptance criteria still missing evidence: none
                - Waivers checked: yes

                ## Residual Risk And Waivers

                Pending:
                - none

                ## Workflow Retro Signals

                - Escaped defect or near miss: none
                - Repeated finding or waiver pattern: none
                - Suggested reusable fix: none
                """,
            )

        if include_test:
            self.write_text(
                root,
                f"{packet_rel}/test-report.md",
                f"""
                # Test Report

                ## Execution Context

                - Task ID: `{task_id}`
                - Execution packet: `{packet_rel}`
                - Branch or worktree: `codex/{task_id}`

                ## Commands

                | Command | Purpose | Result |
                | --- | --- | --- |
                | `python3 -m unittest` | demo | `passed` |

                ## Behavior Matrix

                | Scenario | Level | Evidence | Status |
                | --- | --- | --- | --- |
                | demo behavior | repo | unittest | `passed` |

                ## Acceptance Criteria Trace

                | Acceptance criterion | Evidence | Status | Gap |
                | --- | --- | --- | --- |
                | packet stays coherent | unittest | `passed` | none |

                ## Evidence

                Verified:
                - Tests passed.

                ## Rollback And Observability Checks

                Verified:
                - Rollback note checked.

                ## Coverage Gaps And Follow-Ups

                Pending:
                - none
                """,
            )

        if include_release:
            self.write_text(
                root,
                f"{packet_rel}/release-rollout-note.md",
                """
                # Release And Rollout Note

                ## Change Summary

                Verified:
                - Demo rollout note.

                ## Migration Notes

                Verified:
                - none

                ## Rollout Steps

                1. Review.
                2. Ship.
                3. Watch.

                ## Rollback And Stop Conditions

                Verified:
                - Revert if needed.

                ## Fallback And Compatibility

                Verified:
                - none

                ## Open Risks

                Pending:
                - none
                """,
            )

    def test_preflight_fails_when_required_plan_artifacts_are_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            (repo_root / "docs" / "execution").mkdir(parents=True, exist_ok=True)
            result = self.run_guard(repo_root, "preflight", "--tier", "T1")

            self.assertEqual(result.returncode, 1, msg=result.stdout + result.stderr)
            self.assertIn("WF-PLAN", result.stdout)
            self.assertIn("working-memory.md", result.stdout)
            self.assertIn("plan.md", result.stdout)

    def test_preflight_is_light_for_t0_without_packet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            result = self.run_guard(repo_root, "preflight", "--tier", "T0")

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("Result: passed", result.stdout)

    def test_preflight_uses_top_level_packet_when_branch_task_packet_does_not_exist(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            subprocess.run(["git", "init", "-q", str(repo_root)], check=True, capture_output=True, text=True)
            subprocess.run(
                ["git", "-C", str(repo_root), "checkout", "-b", "codex/demo"],
                check=True,
                capture_output=True,
                text=True,
            )
            self.write_ready_packet(repo_root, tier="T1", task_id="top-level-demo")

            result = self.run_guard(repo_root, "preflight")

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("docs/execution", result.stdout)
            self.assertNotIn("docs/execution/tasks/demo", result.stdout)

    def test_preflight_blocks_t2_when_rollback_notes_are_still_placeholder(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            self.write_ready_packet(
                repo_root,
                tier="T2",
                adr_ready=True,
                include_t2_rollback_notes=False,
            )

            result = self.run_guard(repo_root, "preflight", "--tier", "T2")

            self.assertEqual(result.returncode, 1, msg=result.stdout + result.stderr)
            self.assertIn("WF-PLAN", result.stdout)
            self.assertIn("rollback", result.stdout.lower())

    def test_commit_warns_for_t1_behavior_change_without_test_report(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            self.write_ready_packet(repo_root, tier="T1", adr_ready=True)

            result = self.run_guard(
                repo_root,
                "commit",
                "--tier",
                "T1",
                "--changed-file",
                "tests/test_example.py",
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("[WARNING] WF-TEST-EVIDENCE", result.stdout)
            self.assertIn("Result: warnings", result.stdout)

    def test_commit_blocks_for_t2_control_surface_change_without_adr(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            self.write_ready_packet(repo_root, tier="T2", adr_ready=False)

            result = self.run_guard(
                repo_root,
                "commit",
                "--tier",
                "T2",
                "--changed-file",
                "AGENTS.md",
            )

            self.assertEqual(result.returncode, 1, msg=result.stdout + result.stderr)
            self.assertIn("WF-ADR", result.stdout)
            self.assertIn("Result: failed", result.stdout)

    def test_commit_counts_research_note_as_packet_freshness_update(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            self.write_ready_packet(
                repo_root,
                tier="T1",
                adr_ready=True,
                include_test=True,
                include_research_note=True,
            )

            result = self.run_guard(
                repo_root,
                "commit",
                "--tier",
                "T1",
                "--changed-file",
                "scripts/workflow/demo.py",
                "--changed-file",
                "docs/execution/research-note.md",
                "--changed-file",
                "docs/execution/test-report.md",
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertNotIn("WF-PACKET-FRESHNESS", result.stdout)

    def test_ship_blocks_when_t2_closeout_artifacts_are_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            self.write_ready_packet(repo_root, tier="T2", adr_ready=True)

            result = self.run_guard(
                repo_root,
                "ship",
                "--tier",
                "T2",
                "--changed-file",
                "AGENTS.md",
            )

            self.assertEqual(result.returncode, 1, msg=result.stdout + result.stderr)
            self.assertIn("WF-REVIEW", result.stdout)
            self.assertIn("WF-TEST-EVIDENCE", result.stdout)
            self.assertIn("WF-RELEASE-HYGIENE", result.stdout)

    def test_ship_passes_for_complete_t2_packet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            repo_root = Path(tmp_dir)
            self.write_ready_packet(
                repo_root,
                tier="T2",
                adr_ready=True,
                include_review=True,
                include_test=True,
                include_release=True,
            )

            result = self.run_guard(
                repo_root,
                "ship",
                "--tier",
                "T2",
                "--changed-file",
                "AGENTS.md",
                "--changed-file",
                "docs/execution/plan.md",
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("Result: passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
