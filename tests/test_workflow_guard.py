from __future__ import annotations

import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path


class WorkflowGuardTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]

    def run_repo_kit(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.root / "scripts" / "workflow" / "repo_kit.py"), *args],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def init_git_repo(self, repo_root: Path) -> None:
        repo_root.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "-q", "-b", "main", str(repo_root)], check=True, capture_output=True, text=True)
        subprocess.run(
            ["git", "-C", str(repo_root), "config", "user.email", "codex@example.com"],
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            ["git", "-C", str(repo_root), "config", "user.name", "Codex Tests"],
            check=True,
            capture_output=True,
            text=True,
        )

    def init_bare_remote(self, repo_root: Path) -> None:
        repo_root.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "-q", "--bare", str(repo_root)], check=True, capture_output=True, text=True)

    def commit_all(self, repo_root: Path, message: str) -> None:
        subprocess.run(["git", "-C", str(repo_root), "add", "-A"], check=True, capture_output=True, text=True)
        subprocess.run(
            ["git", "-C", str(repo_root), "commit", "-q", "-m", message],
            check=True,
            capture_output=True,
            text=True,
        )

    def bootstrap_repo(self, repo_root: Path, *extra_args: str) -> None:
        result = self.run_repo_kit(
            "init",
            "--repo",
            str(repo_root),
            "--source",
            str(self.root),
            *extra_args,
            "--yes",
        )
        self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)

    def write_text(self, root: Path, relative_path: str, content: str) -> None:
        path = root / relative_path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(textwrap.dedent(content).strip() + "\n", encoding="utf-8")

    def write_ready_packet(self, root: Path, *, task_id: str, tier: str, include_release: bool) -> None:
        packet_rel = f"docs/execution/tasks/{task_id}"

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
            - Collaboration profile: `solo`
            - Designated trunk: `main`
            - Current gate: `Execute Slice`
            - Current milestone: first slice
            - Isolation mode: `single-thread fallback`
            - Execution packet: `{packet_rel}/`
            - Worktree or branch: `codex/{task_id}`
            - Last updated: `2026-04-05`

            ## Tier Entry Rationale

            Verified:
            - This is non-trivial work.

            ## Gate Status

            | Gate | Status | Notes |
            | --- | --- | --- |
            | Classify | `passed` | ready |
            | Plan Acceptance | `passed` | ready |
            | Challenge | `passed` | ready |
            | Architecture | `passed` | ready |
            | Execute Slice | `in_progress` | ready |
            | Prove And Review | `pending` | later |
            | Merge And Completion | `pending` | later |

            ## Current Milestone

            Verified:
            - The packet is ready.

            ## Milestone Continuation

            - Continue building on this milestone: yes
            - Why: the accepted proof path still fits
            - Required reopen before continuing: none

            ## Decisions

            | Decision | Why | Status | ADR or Note |
            | --- | --- | --- | --- |
            | keep packet current | resumability matters | `accepted` | `docs/adr/ADR-9000-demo.md` |

            ## Drift And Replan

            - Current drift class: `none`
            - Why this drift class fits: no scope drift
            - Trigger: none
            - Reopened gate: none
            - Replan action: none

            ## Blockers And Waivers

            Pending:
            - Blocker:
              Impact: none
              Next action: none

            - Waiver:
              Waiver ID: `WF-SINGLE-THREAD`
              Gate: `Review`
              Why: isolated lanes unavailable
              Risk accepted: lower review independence
              Review by: owner

            ## Next Steps

            1. Validate.
            2. Review.
            3. Close.

            ## Resume Here

            - Start with: packet
            - Then check: plan
            """,
        )

        self.write_text(
            root,
            f"{packet_rel}/plan.md",
            f"""
            # Plan

            ## Objective

            Verified:
            - Ship the slice safely.

            ## Tier And Entry Check

            - Task ID: `{task_id}`
            - Selected tier: `{tier}`
            - Why this tier: shared workflow surface
            - Why a lower tier is not enough: proof and ADR matter
            - Owner: main Codex write lane
            - Isolation expectation: one owner
            - Execution packet: `{packet_rel}/`

            ## Accepted Execution Brief

            Verified:
            - Implement the accepted slice.

            ## Plan Acceptance Criteria

            - The packet, proof, and closeout story agree.

            ## Success Criteria

            | Acceptance criterion | Planned evidence | Failure or regression case to cover | Evidence owner | Status |
            | --- | --- | --- | --- | --- |
            | packet stays coherent | reports | stale packet gets caught | owner | `ready` |

            ## Constraints And Assumptions

            Verified:
            - Keep the packet current.

            Inferred:
            - none

            ## Non-Goals

            - none

            ## Research Triggers

            | Trigger category | Why it applies here | Source to check | Owner | Status |
            | --- | --- | --- | --- | --- |
            | none | local demo | none | owner | `done` |

            Research update rule:
            - If research only confirms the current plan, summarize it here.

            ## Architecture And Control-Surface Triggers

            - Architecture gate required: yes
            - Triggered by: workflow surface
            - Stable boundaries or invariants: packet path stays stable
            - Rejected options worth recording: none
            - Compatibility, migration, or control-surface constraints: none

            ## ADR And Architecture Decision Record

            - ADR required: yes
            - Why: workflow contract
            - Path: `docs/adr/ADR-9000-demo.md`
            - Status: `accepted`
            - Decision owner: owner

            ## Clean-Slate Challenge Gate

            - Clean-slate review required: yes
            - Why: T2 workflow changes need fresh challenge pressure
            - Clean-slate reviewer lane: `clean_slate_reviewer`
            - Clean-slate status: `passed`
            - Clean-slate evidence: challenge feedback was incorporated before implementation
            - Clean-slate waiver ID: none
            - Clean-slate residual risk: none beyond normal review risk

            ## Rollback, Reversibility, And Observability

            Verified:
            - Rollback owner: owner
            - Rollback action: revert the slice
            - Reversibility limits: none in this demo
            - Stop condition: hold if packet and proof stop agreeing
            - Observability signals to watch: packet, tests, review
            - Expected failure modes: stale packet or missing proof

            ## Affected Surfaces

            - `AGENTS.md`

            ## Milestones And Review Loops

            1. [ ] First meaningful slice.
            2. [ ] Prove and review the slice before continuing.
            3. [ ] Next slice or architecture reopen if needed.
            4. [ ] Merge and completion closeout.

            Continuation rule:
            - Keep the packet current.

            ## Codex App Routing

            - Owner lane: main thread
            - Recommended repo `.codex` helpers: `planner`, `clean_slate_reviewer`, `qa_reviewer`, `code_reviewer`
            - Useful slash commands: none
            - Suggested branch: `codex/{task_id}`
            - Suggested worktree: `../worktrees/{task_id}`
            - Handoff or resume note: packet is enough

            ## Validation Strategy

            - Run the guard and check one meaningful edge case.

            ## Docs, Rollout, And Deferred Impact

            - Update rollout note when maintainer-facing behavior changes.

            ## Resume Guide

            - Continue from the packet and proof.
            """,
        )

        self.write_text(
            root,
            f"{packet_rel}/review-report.md",
            f"""
            # Review Report

            ## Packet Context

            - Task ID: `{task_id}`
            - Execution packet: `{packet_rel}/`
            - Branch or worktree: `codex/{task_id}`

            ## Scope

            Verified:
            - Reviewed the slice.

            ## Isolation And Review Mode

            - Review mode: `single-thread fallback`
            - Reviewer lane: owner
            - Inputs reviewed: packet and slice
            - Packet-only review possible: yes
            - Fallback waiver ID: `WF-SINGLE-THREAD`
            - Confidence statement: enough to proceed

            ## Review Lenses

            - correctness
            - regression risk
            - maintainability
            - workflow integrity

            ## Findings

            | Severity | Area | Evidence | Why it matters | Owner | Status |
            | --- | --- | --- | --- | --- | --- |
            | `note` | demo | packet is current | enough for the demo | owner | `resolved` |

            ## Acceptance Trace Review

            - Criteria fully evidenced: demo slice
            - Criteria still missing evidence: none
            - Evidence trust level for next-slice continuation: sufficient

            ## Milestone Decision

            - Safe to build on: yes
            - Drift class seen: `none`
            - Reopened gate: none
            - Continue to next slice: yes

            ## Merge Or Completion Gate

            - Recommendation: `ship`
            - Acceptance criteria still missing evidence: none
            - ADR state checked: yes
            - Waivers checked: yes

            ## Residual Risk And Waivers

            Pending:
            - No additional residual risk in this demo.

            ## Workflow Retro Signals

            - Escaped defect or near miss: none
            - Repeated finding or waiver pattern: none
            - Steward follow-up required: no
            - Suggested reusable fix: none
            """,
        )

        self.write_text(
            root,
            f"{packet_rel}/test-report.md",
            f"""
            # Test Report

            ## Execution Context

            - Task ID: `{task_id}`
            - Execution packet: `{packet_rel}/`
            - Branch or worktree: `codex/{task_id}`

            ## Commands

            | Command | Purpose | Result |
            | --- | --- | --- |
            | `example` | demo | `passed` |

            ## Changed Surface And Test-Level Rationale

            - Changed surface: workflow surface
            - Chosen test level: integration
            - Why this level is enough: boundary behavior matters
            - Happy path covered: yes
            - Edge, failure, or regression covered: yes

            ## Behavior Matrix

            | Scenario | Level | Evidence | Status |
            | --- | --- | --- | --- |
            | demo path | integration | guard run | `passed` |

            ## Acceptance Criteria Trace

            | Acceptance criterion | Evidence | Status | Gap |
            | --- | --- | --- | --- |
            | packet stays coherent | report | `passed` | none |

            ## Evidence

            Verified:
            - Proof is recorded.

            ## Rollback And Observability Checks

            Verified:
            - Rollback and observability were checked.

            ## Coverage Gaps And Follow-Ups

            Pending:
            - No remaining gaps in this demo.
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
                - Demo change.

                ## Migration Notes

                Verified:
                - No migration.

                ## Rollback And Stop Conditions

                Verified:
                - Revert if needed.

                ## Fallback And Compatibility

                Verified:
                - No fallback path.

                ## Open Risks

                Pending:
                - No open rollout risk.
                """,
            )

        self.write_text(
            root,
            "docs/adr/ADR-9000-demo.md",
            """
            # Demo ADR

            Accepted.
            """,
        )

    def run_guard(self, repo_root: Path, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(repo_root / "scripts" / "workflow" / "workflow_guard.py"), *args, "--repo-root", str(repo_root)],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def clone_peer_repo(self, remote_root: Path, clone_root: Path) -> None:
        subprocess.run(
            ["git", "clone", "-q", str(remote_root), str(clone_root)],
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            ["git", "-C", str(clone_root), "config", "user.email", "peer@example.com"],
            check=True,
            capture_output=True,
            text=True,
        )
        subprocess.run(
            ["git", "-C", str(clone_root), "config", "user.name", "Peer Tests"],
            check=True,
            capture_output=True,
            text=True,
        )

    def test_setup_worktree_creates_task_packet_and_validate_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)
            self.bootstrap_repo(target_repo)

            result = subprocess.run(
                [
                    "./scripts/workflow/setup-worktree.sh",
                    "--task-id",
                    "demo-task",
                    "--tier",
                    "T1",
                    "--validate",
                ],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertTrue((target_repo / "docs" / "execution" / "tasks" / "demo-task" / "working-memory.md").exists())
            self.assertIn("Workflow validation: ok", result.stdout)

    def test_preflight_fails_for_template_packet_and_passes_for_ready_t2_packet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)
            self.bootstrap_repo(target_repo)

            setup = subprocess.run(
                ["./scripts/workflow/setup-worktree.sh", "--task-id", "demo-task", "--tier", "T2"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(setup.returncode, 0, msg=setup.stdout + setup.stderr)

            failed = subprocess.run(
                ["./scripts/workflow/preflight.sh", "--task-id", "demo-task"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("WF-PLAN", failed.stdout)

            self.write_ready_packet(target_repo, task_id="demo-task", tier="T2", include_release=True)

            passed = subprocess.run(
                ["./scripts/workflow/preflight.sh", "--task-id", "demo-task"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(passed.returncode, 0, msg=passed.stdout + passed.stderr)
            self.assertIn("Result: passed", passed.stdout)

    def test_preflight_requires_explicit_t2_clean_slate_status(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)
            self.bootstrap_repo(target_repo)

            subprocess.run(
                ["./scripts/workflow/setup-worktree.sh", "--task-id", "demo-task", "--tier", "T2"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.write_ready_packet(target_repo, task_id="demo-task", tier="T2", include_release=True)

            plan_path = target_repo / "docs" / "execution" / "tasks" / "demo-task" / "plan.md"
            broken_plan = plan_path.read_text(encoding="utf-8").replace(
                "- Clean-slate status: `passed`\n",
                "- Clean-slate status: `pending`\n",
            )
            plan_path.write_text(broken_plan, encoding="utf-8")

            failed = subprocess.run(
                ["./scripts/workflow/preflight.sh", "--task-id", "demo-task"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("WF-CHALLENGE", failed.stdout)

    def test_ship_check_requires_release_note_for_t2(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)
            self.bootstrap_repo(target_repo)

            subprocess.run(
                ["./scripts/workflow/setup-worktree.sh", "--task-id", "demo-task", "--tier", "T2"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.write_ready_packet(target_repo, task_id="demo-task", tier="T2", include_release=False)

            failed = self.run_guard(
                target_repo,
                "ship",
                "--task-id",
                "demo-task",
                "--changed-file",
                "AGENTS.md",
                "--changed-file",
                "docs/execution/tasks/demo-task/working-memory.md",
            )
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("WF-RELEASE-HYGIENE", failed.stdout)

            self.write_ready_packet(target_repo, task_id="demo-task", tier="T2", include_release=True)

            passed = self.run_guard(
                target_repo,
                "ship",
                "--task-id",
                "demo-task",
                "--changed-file",
                "AGENTS.md",
                "--changed-file",
                "docs/execution/tasks/demo-task/working-memory.md",
            )
            self.assertEqual(passed.returncode, 0, msg=passed.stdout + passed.stderr)
            self.assertIn("Result: passed", passed.stdout)

    def test_preflight_requires_clean_checkout_in_coop_mode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            remote_repo = (Path(tmp_dir) / "remote.git").resolve()
            self.init_git_repo(target_repo)
            self.init_bare_remote(remote_repo)
            subprocess.run(
                ["git", "-C", str(target_repo), "remote", "add", "origin", str(remote_repo)],
                check=True,
                capture_output=True,
                text=True,
            )
            self.bootstrap_repo(target_repo, "--collaboration", "co-op", "--trunk-branch", "main")
            self.commit_all(target_repo, "bootstrap repo kit")
            subprocess.run(
                ["git", "-C", str(target_repo), "push", "-u", "origin", "main"],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                ["git", "-C", str(target_repo), "checkout", "-q", "-b", "codex/demo-task"],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                ["./scripts/workflow/setup-worktree.sh", "--task-id", "demo-task", "--tier", "T2"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.write_ready_packet(target_repo, task_id="demo-task", tier="T2", include_release=True)
            packet_path = target_repo / "docs" / "execution" / "tasks" / "demo-task" / "working-memory.md"
            packet_text = packet_path.read_text(encoding="utf-8").replace(
                "- Collaboration profile: `solo`\n",
                "- Collaboration profile: `co-op`\n",
            )
            packet_path.write_text(packet_text, encoding="utf-8")
            self.commit_all(target_repo, "prepare ready coop packet")

            (target_repo / "README.md").write_text("dirty\n", encoding="utf-8")

            failed = subprocess.run(
                ["./scripts/workflow/preflight.sh", "--task-id", "demo-task"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("WF-SYNC-DIRTY", failed.stdout)

    def test_ship_check_fails_when_branch_is_stale_in_coop_mode(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            remote_repo = (Path(tmp_dir) / "remote.git").resolve()
            peer_repo = (Path(tmp_dir) / "peer").resolve()
            self.init_git_repo(target_repo)
            self.init_bare_remote(remote_repo)
            subprocess.run(
                ["git", "-C", str(target_repo), "remote", "add", "origin", str(remote_repo)],
                check=True,
                capture_output=True,
                text=True,
            )
            self.bootstrap_repo(target_repo, "--collaboration", "co-op", "--trunk-branch", "main")
            self.commit_all(target_repo, "bootstrap repo kit")
            subprocess.run(
                ["git", "-C", str(target_repo), "push", "-u", "origin", "main"],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                ["git", "-C", str(target_repo), "checkout", "-q", "-b", "codex/demo-task"],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                ["./scripts/workflow/setup-worktree.sh", "--task-id", "demo-task", "--tier", "T2"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.write_ready_packet(target_repo, task_id="demo-task", tier="T2", include_release=True)
            packet_path = target_repo / "docs" / "execution" / "tasks" / "demo-task" / "working-memory.md"
            packet_text = packet_path.read_text(encoding="utf-8").replace(
                "- Collaboration profile: `solo`\n",
                "- Collaboration profile: `co-op`\n",
            )
            packet_path.write_text(packet_text, encoding="utf-8")
            self.commit_all(target_repo, "prepare task branch")

            self.clone_peer_repo(remote_repo, peer_repo)
            (peer_repo / "README.md").write_text("peer change\n", encoding="utf-8")
            subprocess.run(["git", "-C", str(peer_repo), "add", "README.md"], check=True, capture_output=True, text=True)
            subprocess.run(
                ["git", "-C", str(peer_repo), "commit", "-q", "-m", "advance trunk"],
                check=True,
                capture_output=True,
                text=True,
            )
            subprocess.run(
                ["git", "-C", str(peer_repo), "push", "origin", "main"],
                check=True,
                capture_output=True,
                text=True,
            )

            failed = self.run_guard(
                target_repo,
                "ship",
                "--task-id",
                "demo-task",
                "--changed-file",
                "AGENTS.md",
                "--changed-file",
                "docs/execution/tasks/demo-task/working-memory.md",
            )
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("WF-SYNC-BRANCH", failed.stdout)
