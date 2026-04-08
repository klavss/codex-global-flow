from __future__ import annotations

import subprocess
import sys
import tomllib
import tempfile
import unittest
from pathlib import Path


class RepoKitTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]

    def run_repo_kit(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "scripts/workflow/repo_kit.py", *args],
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

    def test_init_bootstraps_lean_repo_kit_without_touching_readme_or_creating_live_packet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)
            readme = target_repo / "README.md"
            readme.write_text("# My Repo\n", encoding="utf-8")

            result = self.run_repo_kit(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertTrue((target_repo / "AGENTS.md").exists())
            self.assertTrue((target_repo / ".codex" / "config.toml").exists())
            self.assertTrue((target_repo / ".codex" / "workflow.toml").exists())
            self.assertTrue((target_repo / "docs" / "workflow.md").exists())
            self.assertTrue((target_repo / "docs" / "task-packets.md").exists())
            self.assertTrue((target_repo / "docs" / "execution" / "templates" / "working-memory.md").exists())
            self.assertTrue((target_repo / "docs" / "adr" / "ADR-template.md").exists())
            self.assertTrue((target_repo / "scripts" / "workflow" / "repo_kit.py").exists())
            self.assertTrue((target_repo / "scripts" / "workflow" / "sync-check.sh").exists())
            self.assertTrue((target_repo / "scripts" / "workflow" / "sync_check.py").exists())
            self.assertEqual(readme.read_text(encoding="utf-8"), "# My Repo\n")
            self.assertTrue((target_repo / "docs" / "execution" / "tasks").is_dir())
            self.assertFalse((target_repo / "docs" / "execution" / "tasks" / "demo-task").exists())
            self.assertFalse((target_repo / "package").exists())
            self.assertFalse((target_repo / "scripts" / "install.sh").exists())
            self.assertFalse((target_repo / ".codex" / "hooks.json").exists())

    def test_doctor_passes_for_bootstrapped_repo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_repo_kit(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)

            result = self.run_repo_kit("doctor", "--repo", str(target_repo))

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("Result: passed", result.stdout)
            self.assertIn("setup-worktree.sh", result.stdout)

    def test_init_overwrite_refreshes_managed_files_without_touching_live_task_packets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_repo_kit(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)

            managed_file = target_repo / "docs" / "workflow.md"
            managed_file.write_text("stale\n", encoding="utf-8")

            task_packet_dir = target_repo / "docs" / "execution" / "tasks" / "demo-task"
            task_packet_dir.mkdir(parents=True, exist_ok=True)
            task_plan = task_packet_dir / "plan.md"
            task_plan.write_text("keep this task packet\n", encoding="utf-8")

            result = self.run_repo_kit(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--overwrite",
                "--yes",
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertEqual(
                managed_file.read_text(encoding="utf-8"),
                (self.root / "docs" / "workflow.md").read_text(encoding="utf-8"),
            )
            self.assertEqual(task_plan.read_text(encoding="utf-8"), "keep this task packet\n")
            self.assertIn("Live task packets under docs/execution/tasks/ are never touched", result.stdout)

    def test_doctor_fails_when_a_core_marker_is_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_repo_kit(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)

            workflow_doc = target_repo / "docs" / "workflow.md"
            workflow_doc.write_text("# Workflow\n", encoding="utf-8")

            result = self.run_repo_kit("doctor", "--repo", str(target_repo))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Missing contract marker in docs/workflow.md", result.stdout)

    def test_init_can_enable_coop_profile(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            result = self.run_repo_kit(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--collaboration",
                "co-op",
                "--trunk-branch",
                "trunk",
                "--yes",
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            config = tomllib.loads((target_repo / ".codex" / "workflow.toml").read_text(encoding="utf-8"))
            self.assertEqual(config["collaboration"]["mode"], "co-op")
            self.assertEqual(config["collaboration"]["trunk_branch"], "trunk")
            self.assertEqual(config["collaboration"]["remote_name"], "origin")
