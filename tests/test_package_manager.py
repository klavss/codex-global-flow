from __future__ import annotations

from argparse import Namespace
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import scripts.package_manager as package_manager


class PackageManagerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.root = Path(__file__).resolve().parents[1]

    def run_package_manager(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "scripts/package_manager.py", *args],
            cwd=self.root,
            capture_output=True,
            text=True,
            check=False,
        )

    def init_git_repo(self, repo_root: Path) -> None:
        repo_root.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "init", "-q", str(repo_root)], check=True, capture_output=True, text=True)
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

    def test_repo_kit_init_bootstraps_workflow_surfaces_without_creating_task_packet(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)
            readme = target_repo / "README.md"
            readme.write_text("# My Repo\n", encoding="utf-8")

            result = self.run_package_manager(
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
            self.assertTrue((target_repo / "docs" / "execution" / "tasks" / "README.md").exists())
            self.assertTrue((target_repo / "scripts" / "workflow" / "init-task-packet.sh").exists())
            self.assertTrue((target_repo / "package" / "install-spec.json").exists())
            self.assertEqual(readme.read_text(encoding="utf-8"), "# My Repo\n")
            self.assertFalse((target_repo / "docs" / "execution" / "tasks" / "demo-task").exists())
            self.assertFalse((target_repo / "docs" / "execution" / "plan.md").exists())
            self.assertIn("Task packets are still initialized separately", result.stdout)

    def test_repo_kit_doctor_passes_for_bootstrapped_repo(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_package_manager(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)

            result = self.run_package_manager("doctor", "--repo", str(target_repo))

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("Result: passed", result.stdout)
            self.assertIn("Task packets remain a separate lifecycle", result.stdout)

    def test_repo_kit_bootstrap_supports_fresh_setup_task_packet_validation_and_doctor(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_package_manager(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)

            setup_result = subprocess.run(
                ["./scripts/workflow/setup-worktree.sh"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(setup_result.returncode, 0, msg=setup_result.stdout + setup_result.stderr)
            self.assertTrue((target_repo / "docs" / "execution" / "tasks").exists())

            init_packet_result = subprocess.run(
                ["./scripts/workflow/init-task-packet.sh", "--task-id", "demo-task", "--tier", "T1", "--mode", "worktree"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(
                init_packet_result.returncode,
                0,
                msg=init_packet_result.stdout + init_packet_result.stderr,
            )

            validate_result = subprocess.run(
                ["./scripts/workflow/validate-worktree.sh", "--task-id", "demo-task"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(validate_result.returncode, 0, msg=validate_result.stdout + validate_result.stderr)

            doctor_result = self.run_package_manager("doctor", "--repo", str(target_repo))
            self.assertEqual(doctor_result.returncode, 0, msg=doctor_result.stdout + doctor_result.stderr)

    def test_run_repo_tests_skips_cleanly_for_bootstrapped_repo_without_tests_dir(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_package_manager(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)
            self.assertFalse((target_repo / "tests").exists())

            result = subprocess.run(
                ["./scripts/workflow/run-repo-tests.sh"],
                cwd=target_repo,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("No tests/ directory found.", result.stdout)
            self.assertIn("Result: skipped", result.stdout)

    def test_repo_kit_doctor_fails_when_contract_markers_are_missing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_package_manager(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)

            tasks_readme = target_repo / "docs" / "execution" / "tasks" / "README.md"
            tasks_readme.write_text("# Task Packets\n", encoding="utf-8")

            result = self.run_package_manager("doctor", "--repo", str(target_repo))

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Missing contract marker in docs/execution/tasks/README.md", result.stdout)

    def test_repo_kit_upgrade_refreshes_managed_files_without_touching_task_packets(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            target_repo = (Path(tmp_dir) / "target").resolve()
            self.init_git_repo(target_repo)

            init_result = self.run_package_manager(
                "init",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )
            self.assertEqual(init_result.returncode, 0, msg=init_result.stdout + init_result.stderr)

            managed_file = target_repo / "docs" / "execution" / "README.md"
            managed_file.write_text("# stale\n", encoding="utf-8")

            task_packet_dir = target_repo / "docs" / "execution" / "tasks" / "demo-task"
            task_packet_dir.mkdir(parents=True, exist_ok=True)
            task_plan = task_packet_dir / "plan.md"
            task_plan.write_text("keep this task packet\n", encoding="utf-8")

            result = self.run_package_manager(
                "upgrade",
                "--repo",
                str(target_repo),
                "--source",
                str(self.root),
                "--yes",
            )

            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertEqual(
                managed_file.read_text(encoding="utf-8"),
                (self.root / "docs" / "execution" / "README.md").read_text(encoding="utf-8"),
            )
            self.assertEqual(task_plan.read_text(encoding="utf-8"), "keep this task packet\n")
            self.assertIn("Live task packets were not touched", result.stdout)

    def test_dry_run_does_not_mutate_home(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            home = (Path(tmp_dir) / "home").resolve()
            data_dir = (Path(tmp_dir) / "data").resolve()
            result = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--dry-run",
            )
            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertIn("Dry-run preflight", result.stdout)
            self.assertIn("portable global base", result.stdout)
            self.assertFalse((home / ".codex").exists())
            self.assertFalse((home / ".agents").exists())
            self.assertFalse(data_dir.exists())

    def test_install_into_empty_home_creates_managed_layout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            home = (Path(tmp_dir) / "home").resolve()
            data_dir = (Path(tmp_dir) / "data").resolve()
            result = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertTrue((home / ".codex" / "AGENTS.md").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "planner.toml").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "clean_slate_reviewer.toml").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "architecture_reviewer.toml").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "implementation_worker.toml").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "code_reviewer.toml").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "qa_reviewer.toml").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "context_keeper.toml").is_symlink())
            self.assertTrue((home / ".codex" / "agents" / "workflow_steward.toml").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade-plan").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade-review").is_symlink())

            self.assertEqual(
                (home / ".codex" / "AGENTS.md").resolve(),
                data_dir / "repo" / "package" / "codex-home" / "AGENTS.md",
            )
            self.assertEqual(
                (home / ".codex" / "agents" / "planner.toml").resolve(),
                data_dir / "repo" / "package" / "codex-home" / "agents" / "planner.toml",
            )

            agents_text = (home / ".codex" / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("portable global guidance only", agents_text.lower())
            self.assertIn("## Editing Policy", agents_text)
            self.assertIn("apply_patch", agents_text)
            self.assertIn("Do not delete and recreate an existing file", agents_text)
            self.assertIn("If a full rewrite is necessary", agents_text)
            self.assertIn("$botbrigade", agents_text)
            self.assertIn("repo-specific workflow", agents_text.lower())
            self.assertIn("if no test is added, say why explicitly", agents_text.lower())
            self.assertIn("keep commits focused and readable", agents_text.lower())
            self.assertIn("do not assume repo-specific paths", agents_text.lower())
            self.assertNotIn("docs/execution/working-memory.md", agents_text)
            self.assertNotIn("./scripts/workflow/preflight.sh", agents_text)
            self.assertNotIn("docs/workflow-enforcement.md", agents_text)

            config_text = (home / ".codex" / "config.toml").read_text(encoding="utf-8")
            self.assertIn("[agents.planner]", config_text)
            self.assertIn("[agents.clean_slate_reviewer]", config_text)
            self.assertIn("[agents.architecture_reviewer]", config_text)
            self.assertIn("[agents.workflow_steward]", config_text)
            self.assertIn("[mcp_servers.openaiDeveloperDocs]", config_text)
            self.assertIn("multi_agent = true", config_text)
            self.assertNotIn("[agents.plan_critic]", config_text)
            self.assertNotIn("[agents.test_designer]", config_text)
            self.assertNotIn("[agents.pr_explorer]", config_text)
            self.assertNotIn("[mcp_servers.sentry]", config_text)

            manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["package_name"], "Codex Global Flow")
            self.assertTrue((data_dir / "repo").exists())

    def test_botbrigade_only_install_only_manages_skills(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            home = (Path(tmp_dir) / "home").resolve()
            data_dir = (Path(tmp_dir) / "data").resolve()
            result = self.run_package_manager(
                "install",
                "--profile",
                "botbrigade-only",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(result.returncode, 0, msg=result.stdout + result.stderr)
            self.assertFalse((home / ".codex").exists())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade-plan").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade-review").is_symlink())

            manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["package_name"], "Codex Global Flow (BotBrigade-only)")
            self.assertEqual(manifest["install_profile"], "botbrigade-only")
            self.assertEqual(manifest["config"]["managed_tables"], [])
            self.assertEqual(manifest["config"]["managed_feature_keys"], [])
            self.assertEqual(len(manifest["entries"]), 3)

            uninstall_result = self.run_package_manager(
                "uninstall",
                "--profile",
                "botbrigade-only",
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(uninstall_result.returncode, 0, msg=uninstall_result.stdout + uninstall_result.stderr)
            self.assertFalse((home / ".agents" / "skills" / "botbrigade").exists())
            self.assertFalse((home / ".agents" / "skills" / "botbrigade-plan").exists())
            self.assertFalse((home / ".agents" / "skills" / "botbrigade-review").exists())
            self.assertFalse(data_dir.exists())

    def test_install_preserves_personal_defaults_and_restores_on_uninstall(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            home = (Path(tmp_dir) / "home").resolve()
            data_dir = (Path(tmp_dir) / "data").resolve()
            codex_dir = home / ".codex"
            skills_dir = home / ".agents" / "skills"
            agents_dir = codex_dir / "agents"
            agents_dir.mkdir(parents=True, exist_ok=True)
            skills_dir.mkdir(parents=True, exist_ok=True)

            original_agents = "# my original global agents\n"
            original_config = "\n".join(
                [
                    'model = "gpt-5.4"',
                    'model_reasoning_effort = "xhigh"',
                    'approval_policy = "on-request"',
                    "",
                    "[features]",
                    "undo = false",
                    "",
                    "[agents.custom_helper]",
                    'description = "leave me alone"',
                    "",
                    "[agents.planner]",
                    'description = "my old planner"',
                    "",
                ]
            )
            original_planner = 'model = "gpt-5.4-mini"\n'
            original_skill_file = skills_dir / "botbrigade" / "SKILL.md"
            (codex_dir / "AGENTS.md").write_text(original_agents, encoding="utf-8")
            (codex_dir / "config.toml").write_text(original_config, encoding="utf-8")
            (agents_dir / "planner.toml").write_text(original_planner, encoding="utf-8")
            original_skill_file.parent.mkdir(parents=True, exist_ok=True)
            original_skill_file.write_text("# old skill\n", encoding="utf-8")

            install_result = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(install_result.returncode, 0, msg=install_result.stdout + install_result.stderr)

            config_text = (codex_dir / "config.toml").read_text(encoding="utf-8")
            self.assertIn('model = "gpt-5.4"', config_text)
            self.assertIn('model_reasoning_effort = "xhigh"', config_text)
            self.assertIn('approval_policy = "on-request"', config_text)
            self.assertIn("undo = false", config_text)
            self.assertIn("[agents.custom_helper]", config_text)
            self.assertIn("[agents.planner]", config_text)
            self.assertIn("Read-only Gate 1 planning helper", config_text)
            self.assertIn("[agents.architecture_reviewer]", config_text)
            self.assertIn("[agents.workflow_steward]", config_text)
            self.assertIn("multi_agent = true", config_text)
            self.assertNotIn("[agents.plan_critic]", config_text)

            manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            backup_targets = {entry["target"] for entry in manifest["entries"] if entry.get("backup")}
            self.assertIn(str(codex_dir / "AGENTS.md"), backup_targets)
            self.assertIn(str(codex_dir / "config.toml"), backup_targets)
            self.assertIn(str(agents_dir / "planner.toml"), backup_targets)
            self.assertIn(str(skills_dir / "botbrigade"), backup_targets)

            uninstall_result = self.run_package_manager(
                "uninstall",
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(uninstall_result.returncode, 0, msg=uninstall_result.stdout + uninstall_result.stderr)
            self.assertEqual((codex_dir / "AGENTS.md").read_text(encoding="utf-8"), original_agents)
            self.assertEqual((codex_dir / "config.toml").read_text(encoding="utf-8"), original_config)
            self.assertEqual((agents_dir / "planner.toml").read_text(encoding="utf-8"), original_planner)
            self.assertEqual(original_skill_file.read_text(encoding="utf-8"), "# old skill\n")
            self.assertFalse(data_dir.exists())

    def test_reinstall_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            home = (Path(tmp_dir) / "home").resolve()
            data_dir = (Path(tmp_dir) / "data").resolve()

            first = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(first.returncode, 0, msg=first.stdout + first.stderr)
            manifest_first = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            config_first = (home / ".codex" / "config.toml").read_text(encoding="utf-8")

            second = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(second.returncode, 0, msg=second.stdout + second.stderr)
            manifest_second = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            config_second = (home / ".codex" / "config.toml").read_text(encoding="utf-8")

            self.assertEqual(manifest_first["backup_root"], manifest_second["backup_root"])
            self.assertEqual(config_first, config_second)

    def test_upgrade_from_legacy_bridge_migrates_to_canonical_helpers(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir).resolve()
            home = temp_root / "home"
            data_dir = temp_root / "data"
            managed_repo = data_dir / "repo"
            backup_root = data_dir / "backups" / "legacy"
            codex_dir = home / ".codex"
            agents_dir = codex_dir / "agents"
            skills_dir = home / ".agents" / "skills"

            shutil.copytree(
                self.root,
                managed_repo,
                ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", "*.pyc"),
            )
            legacy_package_dir = managed_repo / "package" / "codex-home"
            legacy_package_dir.mkdir(parents=True, exist_ok=True)
            (legacy_package_dir / "AGENTS.md").write_text("# legacy packaged agents\n", encoding="utf-8")
            legacy_agents_dir = managed_repo / "package" / "codex-home" / "agents"
            legacy_agents_dir.mkdir(parents=True, exist_ok=True)
            (legacy_agents_dir / "plan_critic.toml").write_text('model = "gpt-5.4-mini"\n', encoding="utf-8")
            (legacy_agents_dir / "docs_researcher.toml").write_text('model = "gpt-5.4-mini"\n', encoding="utf-8")
            (legacy_agents_dir / "architecture_reviewer.toml").write_text('model = "gpt-5.4"\n', encoding="utf-8")
            (legacy_agents_dir / "reviewer.toml").write_text('model = "gpt-5.4"\n', encoding="utf-8")
            (legacy_agents_dir / "pr_explorer.toml").write_text('model = "gpt-5.4-mini"\n', encoding="utf-8")
            (legacy_agents_dir / "test_designer.toml").write_text('model = "gpt-5.4"\n', encoding="utf-8")

            original_config = "\n".join(
                [
                    'model = "gpt-5.4"',
                    "",
                    "[agents.plan_critic]",
                    'description = "my original custom critic"',
                    "",
                    "[agents.custom_before_install]",
                    'description = "keep me"',
                    "",
                    "[features]",
                    "multi_agent = false",
                    "",
                ]
            )
            installed_legacy_config = "\n".join(
                [
                    'model = "gpt-5.4"',
                    "",
                    "[agents.plan_critic]",
                    'description = "legacy managed critic"',
                    "",
                    "[agents.docs_researcher]",
                    'description = "legacy managed docs"',
                    "",
                    "[agents.architecture_reviewer]",
                    'description = "legacy managed architect"',
                    "",
                    "[agents.reviewer]",
                    'description = "legacy managed reviewer"',
                    "",
                    "[agents.pr_explorer]",
                    'description = "legacy managed explorer"',
                    "",
                    "[agents.test_designer]",
                    'description = "legacy managed tester"',
                    "",
                    "[agents.custom_before_install]",
                    'description = "keep me"',
                    "",
                    "[mcp_servers.openaiDeveloperDocs]",
                    'url = "https://developers.openai.com/mcp"',
                    "required = false",
                    "",
                    "[mcp_servers.context7]",
                    'command = "npx"',
                    "",
                    "[mcp_servers.sentry]",
                    'url = "https://mcp.sentry.dev/mcp"',
                    "required = false",
                    "",
                    "[features]",
                    "multi_agent = true",
                    "",
                ]
            )
            original_plan_critic = 'model = "gpt-5.4-mini"\n'

            codex_dir.mkdir(parents=True, exist_ok=True)
            agents_dir.mkdir(parents=True, exist_ok=True)
            skills_dir.mkdir(parents=True, exist_ok=True)
            backup_root.mkdir(parents=True, exist_ok=True)

            (codex_dir / "AGENTS.md").unlink(missing_ok=True)
            (codex_dir / "config.toml").write_text(installed_legacy_config, encoding="utf-8")
            (backup_root / "config.toml").write_text(original_config, encoding="utf-8")
            (backup_root / "plan_critic.toml").write_text(original_plan_critic, encoding="utf-8")

            legacy_links = [
                ("package/codex-home/AGENTS.md", codex_dir / "AGENTS.md", None),
                ("package/codex-home/agents/plan_critic.toml", agents_dir / "plan_critic.toml", str(backup_root / "plan_critic.toml")),
                ("package/codex-home/agents/docs_researcher.toml", agents_dir / "docs_researcher.toml", None),
                ("package/codex-home/agents/architecture_reviewer.toml", agents_dir / "architecture_reviewer.toml", None),
                ("package/codex-home/agents/reviewer.toml", agents_dir / "reviewer.toml", None),
                ("package/codex-home/agents/pr_explorer.toml", agents_dir / "pr_explorer.toml", None),
                ("package/codex-home/agents/test_designer.toml", agents_dir / "test_designer.toml", None),
                (".agents/skills/botbrigade", skills_dir / "botbrigade", None),
                (".agents/skills/botbrigade-plan", skills_dir / "botbrigade-plan", None),
                (".agents/skills/botbrigade-review", skills_dir / "botbrigade-review", None),
            ]
            legacy_entries = []
            for source_relative, target, backup in legacy_links:
                source = managed_repo / source_relative
                target.parent.mkdir(parents=True, exist_ok=True)
                if target.exists() or target.is_symlink():
                    target.unlink()
                target.symlink_to(source)
                kind = "directory" if source.is_dir() else "file"
                legacy_entries.append(
                    {
                        "target": str(target),
                        "source": str(source),
                        "kind": f"link:{kind}",
                        "backup": backup,
                    }
                )

            legacy_entries.append(
                {
                    "target": str(codex_dir / "config.toml"),
                    "source": str(managed_repo / "package" / "codex-home" / "config.workflow.toml"),
                    "kind": "merged-config",
                    "backup": str(backup_root / "config.toml"),
                }
            )

            legacy_manifest = {
                "manifest_version": 1,
                "package_name": "Codex Global Flow",
                "install_profile": "full",
                "installed_at": "2026-04-03T00:00:00+00:00",
                "home": str(home),
                "data_dir": str(data_dir),
                "managed_repo": str(managed_repo),
                "backup_root": str(backup_root),
                "source_repo": str(self.root),
                "source_commit": None,
                "config": {
                    "managed_tables": [
                        "agents.plan_critic",
                        "agents.docs_researcher",
                        "agents.architecture_reviewer",
                        "agents.reviewer",
                        "agents.pr_explorer",
                        "agents.test_designer",
                        "mcp_servers.openaiDeveloperDocs",
                        "mcp_servers.context7",
                        "mcp_servers.sentry",
                    ],
                    "managed_feature_keys": ["multi_agent"],
                },
                "entries": legacy_entries,
            }
            data_dir.mkdir(parents=True, exist_ok=True)
            (data_dir / "manifest.json").write_text(json.dumps(legacy_manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

            install_result = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(install_result.returncode, 0, msg=install_result.stdout + install_result.stderr)

            self.assertEqual((codex_dir / "AGENTS.md").resolve(), managed_repo / "package" / "codex-home" / "AGENTS.md")
            self.assertTrue((agents_dir / "planner.toml").is_symlink())
            self.assertTrue((agents_dir / "clean_slate_reviewer.toml").is_symlink())
            self.assertTrue((agents_dir / "code_reviewer.toml").is_symlink())
            self.assertTrue((agents_dir / "qa_reviewer.toml").is_symlink())
            self.assertTrue((agents_dir / "context_keeper.toml").is_symlink())
            self.assertTrue((agents_dir / "workflow_steward.toml").is_symlink())
            self.assertEqual((agents_dir / "plan_critic.toml").read_text(encoding="utf-8"), original_plan_critic)
            self.assertFalse((agents_dir / "reviewer.toml").exists())
            self.assertFalse((agents_dir / "pr_explorer.toml").exists())
            self.assertFalse((agents_dir / "test_designer.toml").exists())

            config_text = (codex_dir / "config.toml").read_text(encoding="utf-8")
            self.assertIn("[agents.planner]", config_text)
            self.assertIn("[agents.clean_slate_reviewer]", config_text)
            self.assertIn("[agents.code_reviewer]", config_text)
            self.assertIn("[agents.qa_reviewer]", config_text)
            self.assertIn("[agents.context_keeper]", config_text)
            self.assertIn("[agents.workflow_steward]", config_text)
            self.assertIn('description = "my original custom critic"', config_text)
            self.assertNotIn('description = "legacy managed critic"', config_text)
            self.assertNotIn("[agents.reviewer]", config_text)
            self.assertNotIn("[agents.pr_explorer]", config_text)
            self.assertNotIn("[agents.test_designer]", config_text)
            self.assertNotIn("[mcp_servers.sentry]", config_text)

            manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["manifest_version"], 2)
            managed_tables = set(manifest["config"]["managed_tables"])
            self.assertIn("agents.planner", managed_tables)
            self.assertIn("agents.workflow_steward", managed_tables)
            self.assertNotIn("agents.plan_critic", managed_tables)
            self.assertNotIn("mcp_servers.sentry", managed_tables)

            uninstall_result = self.run_package_manager(
                "uninstall",
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(uninstall_result.returncode, 0, msg=uninstall_result.stdout + uninstall_result.stderr)
            self.assertEqual((codex_dir / "config.toml").read_text(encoding="utf-8"), original_config)
            self.assertEqual((agents_dir / "plan_critic.toml").read_text(encoding="utf-8"), original_plan_critic)
            self.assertFalse((agents_dir / "planner.toml").exists())
            self.assertFalse(data_dir.exists())

    def test_upgrade_from_current_v2_bridge_repoints_to_packaged_global_base(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir).resolve()
            home = temp_root / "home"
            data_dir = temp_root / "data"
            managed_repo = data_dir / "repo"
            backup_root = data_dir / "backups" / "current-v2"
            codex_dir = home / ".codex"
            agents_dir = codex_dir / "agents"
            skills_dir = home / ".agents" / "skills"

            shutil.copytree(
                self.root,
                managed_repo,
                ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", "*.pyc"),
            )

            original_agents = "# my global defaults\n"
            original_planner = 'model = "gpt-5.4-mini"\n'
            original_config = 'model = "gpt-5.4"\n'
            installed_config = "\n".join(
                [
                    'model = "gpt-5.4"',
                    "",
                    "[agents.planner]",
                    'description = "managed planner"',
                    "",
                    "[features]",
                    "multi_agent = true",
                    "",
                ]
            )

            codex_dir.mkdir(parents=True, exist_ok=True)
            agents_dir.mkdir(parents=True, exist_ok=True)
            skills_dir.mkdir(parents=True, exist_ok=True)
            backup_root.mkdir(parents=True, exist_ok=True)

            (backup_root / "AGENTS.md").write_text(original_agents, encoding="utf-8")
            (backup_root / "planner.toml").write_text(original_planner, encoding="utf-8")
            (backup_root / "config.toml").write_text(original_config, encoding="utf-8")

            current_links = [
                ("AGENTS.md", codex_dir / "AGENTS.md", str(backup_root / "AGENTS.md")),
                (".codex/agents/planner.toml", agents_dir / "planner.toml", str(backup_root / "planner.toml")),
                (".codex/agents/clean_slate_reviewer.toml", agents_dir / "clean_slate_reviewer.toml", None),
                (".codex/agents/architecture_reviewer.toml", agents_dir / "architecture_reviewer.toml", None),
                (".codex/agents/implementation_worker.toml", agents_dir / "implementation_worker.toml", None),
                (".codex/agents/code_reviewer.toml", agents_dir / "code_reviewer.toml", None),
                (".codex/agents/qa_reviewer.toml", agents_dir / "qa_reviewer.toml", None),
                (".codex/agents/docs_researcher.toml", agents_dir / "docs_researcher.toml", None),
                (".codex/agents/context_keeper.toml", agents_dir / "context_keeper.toml", None),
                (".codex/agents/workflow_steward.toml", agents_dir / "workflow_steward.toml", None),
                (".agents/skills/botbrigade", skills_dir / "botbrigade", None),
                (".agents/skills/botbrigade-plan", skills_dir / "botbrigade-plan", None),
                (".agents/skills/botbrigade-review", skills_dir / "botbrigade-review", None),
            ]
            current_entries = []
            for source_relative, target, backup in current_links:
                source = managed_repo / source_relative
                target.parent.mkdir(parents=True, exist_ok=True)
                if target.exists() or target.is_symlink():
                    target.unlink()
                target.symlink_to(source)
                kind = "directory" if source.is_dir() else "file"
                current_entries.append(
                    {
                        "target": str(target),
                        "source": str(source),
                        "kind": f"link:{kind}",
                        "backup": backup,
                    }
                )

            (codex_dir / "config.toml").write_text(installed_config, encoding="utf-8")
            current_entries.append(
                {
                    "target": str(codex_dir / "config.toml"),
                    "source": str(managed_repo / "package" / "codex-home" / "config.workflow.toml"),
                    "kind": "merged-config",
                    "backup": str(backup_root / "config.toml"),
                }
            )

            current_manifest = {
                "manifest_version": 2,
                "package_name": "Codex Global Flow",
                "install_profile": "full",
                "installed_at": "2026-04-04T00:00:00+00:00",
                "home": str(home),
                "data_dir": str(data_dir),
                "managed_repo": str(managed_repo),
                "backup_root": str(backup_root),
                "source_repo": str(self.root),
                "source_commit": None,
                "config": {
                    "managed_tables": [
                        "agents.planner",
                        "agents.clean_slate_reviewer",
                        "agents.architecture_reviewer",
                        "agents.implementation_worker",
                        "agents.code_reviewer",
                        "agents.qa_reviewer",
                        "agents.docs_researcher",
                        "agents.context_keeper",
                        "agents.workflow_steward",
                        "mcp_servers.openaiDeveloperDocs",
                        "mcp_servers.context7",
                    ],
                    "managed_feature_keys": ["multi_agent"],
                },
                "entries": current_entries,
            }
            data_dir.mkdir(parents=True, exist_ok=True)
            (data_dir / "manifest.json").write_text(json.dumps(current_manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")

            install_result = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(install_result.returncode, 0, msg=install_result.stdout + install_result.stderr)

            self.assertEqual((codex_dir / "AGENTS.md").resolve(), managed_repo / "package" / "codex-home" / "AGENTS.md")
            self.assertEqual(
                (agents_dir / "planner.toml").resolve(),
                managed_repo / "package" / "codex-home" / "agents" / "planner.toml",
            )

            manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            source_map = {entry["target"]: entry["source"] for entry in manifest["entries"] if entry["kind"].startswith("link:")}
            self.assertEqual(source_map[str(codex_dir / "AGENTS.md")], str(managed_repo / "package" / "codex-home" / "AGENTS.md"))
            self.assertEqual(
                source_map[str(agents_dir / "planner.toml")],
                str(managed_repo / "package" / "codex-home" / "agents" / "planner.toml"),
            )

            uninstall_result = self.run_package_manager(
                "uninstall",
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(uninstall_result.returncode, 0, msg=uninstall_result.stdout + uninstall_result.stderr)
            self.assertEqual((codex_dir / "AGENTS.md").read_text(encoding="utf-8"), original_agents)
            self.assertEqual((agents_dir / "planner.toml").read_text(encoding="utf-8"), original_planner)
            self.assertEqual((codex_dir / "config.toml").read_text(encoding="utf-8"), original_config)
            self.assertFalse(data_dir.exists())

    def test_uninstall_preserves_post_install_config_edits(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            home = (Path(tmp_dir) / "home").resolve()
            data_dir = (Path(tmp_dir) / "data").resolve()

            install_result = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(install_result.returncode, 0, msg=install_result.stdout + install_result.stderr)

            config_path = home / ".codex" / "config.toml"
            config_path.write_text(
                config_path.read_text(encoding="utf-8")
                + '\n[agents.after_install]\ndescription = "keep me"\n',
                encoding="utf-8",
            )

            uninstall_result = self.run_package_manager(
                "uninstall",
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(uninstall_result.returncode, 0, msg=uninstall_result.stdout + uninstall_result.stderr)
            self.assertEqual(
                config_path.read_text(encoding="utf-8"),
                '[agents.after_install]\ndescription = "keep me"\n',
            )

    def test_failed_install_does_not_leave_partial_state(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir).resolve()
            home = temp_root / "home"
            data_dir = temp_root / "data"
            broken_source = temp_root / "source"
            shutil.copytree(self.root, broken_source, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", "*.pyc"))
            shutil.rmtree(broken_source / ".agents" / "skills" / "botbrigade-review")

            result = self.run_package_manager(
                "install",
                "--source",
                str(broken_source),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse((home / ".codex").exists())
            self.assertFalse((home / ".agents").exists())
            self.assertFalse(data_dir.exists())

    def test_failed_reinstall_does_not_break_existing_install(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            temp_root = Path(tmp_dir).resolve()
            home = temp_root / "home"
            data_dir = temp_root / "data"

            first = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(first.returncode, 0, msg=first.stdout + first.stderr)
            botbrigade_review = home / ".agents" / "skills" / "botbrigade-review"
            self.assertTrue(botbrigade_review.is_symlink())
            first_manifest = (data_dir / "manifest.json").read_text(encoding="utf-8")

            broken_source = temp_root / "source"
            shutil.copytree(self.root, broken_source, ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", "*.pyc"))
            shutil.rmtree(broken_source / ".agents" / "skills" / "botbrigade-review")

            second = self.run_package_manager(
                "install",
                "--source",
                str(broken_source),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertNotEqual(second.returncode, 0)
            self.assertTrue(botbrigade_review.is_symlink())
            self.assertTrue(botbrigade_review.resolve().exists())
            self.assertEqual((data_dir / "manifest.json").read_text(encoding="utf-8"), first_manifest)

    def test_failed_reinstall_after_apply_restores_existing_install(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_dir:
            home = (Path(tmp_dir) / "home").resolve()
            data_dir = (Path(tmp_dir) / "data").resolve()

            first = self.run_package_manager(
                "install",
                "--source",
                str(self.root),
                "--home",
                str(home),
                "--data-dir",
                str(data_dir),
                "--yes",
            )
            self.assertEqual(first.returncode, 0, msg=first.stdout + first.stderr)

            codex_dir = home / ".codex"
            planner = codex_dir / "agents" / "planner.toml"
            agents_file = codex_dir / "AGENTS.md"
            manifest_path = data_dir / "manifest.json"
            original_manifest = manifest_path.read_text(encoding="utf-8")
            original_config = (codex_dir / "config.toml").read_text(encoding="utf-8")

            real_write_text = package_manager.write_text

            def fail_manifest_write(path: Path, text: str) -> None:
                if Path(path) == manifest_path:
                    raise RuntimeError("manifest write failure")
                real_write_text(path, text)

            args = Namespace(
                command="install",
                source=str(self.root),
                home=str(home),
                data_dir=str(data_dir),
                profile="full",
                dry_run=False,
                yes=True,
            )

            with mock.patch("scripts.package_manager.write_text", side_effect=fail_manifest_write):
                with self.assertRaises(RuntimeError):
                    package_manager.install(args)

            self.assertTrue(agents_file.is_symlink())
            self.assertTrue(planner.is_symlink())
            self.assertEqual((codex_dir / "config.toml").read_text(encoding="utf-8"), original_config)
            self.assertEqual(manifest_path.read_text(encoding="utf-8"), original_manifest)


if __name__ == "__main__":
    unittest.main()
