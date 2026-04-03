from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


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
            self.assertTrue((home / ".codex" / "agents" / "plan_critic.toml").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade-plan").is_symlink())
            self.assertTrue((home / ".agents" / "skills" / "botbrigade-review").is_symlink())

            agents_text = (home / ".codex" / "AGENTS.md").read_text(encoding="utf-8")
            self.assertIn("CURRENT_WORK.md", agents_text)
            self.assertIn("BACKLOG.md", agents_text)
            self.assertIn("if no test is added, say why explicitly", agents_text.lower())
            self.assertIn("keep commits focused and readable", agents_text)
            self.assertIn("prefer configuration-driven behavior", agents_text)

            config_text = (home / ".codex" / "config.toml").read_text(encoding="utf-8")
            self.assertIn("[agents.plan_critic]", config_text)
            self.assertIn("[mcp_servers.sentry]", config_text)
            self.assertIn("multi_agent = true", config_text)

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
                    "[agents.plan_critic]",
                    'description = "my old critic"',
                    "",
                ]
            )
            original_plan_critic = 'model = "gpt-5.4-mini"\n'
            original_skill_file = skills_dir / "botbrigade" / "SKILL.md"
            (codex_dir / "AGENTS.md").write_text(original_agents, encoding="utf-8")
            (codex_dir / "config.toml").write_text(original_config, encoding="utf-8")
            (agents_dir / "plan_critic.toml").write_text(original_plan_critic, encoding="utf-8")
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
            self.assertIn("[agents.plan_critic]", config_text)
            self.assertIn("Read-only BotBrigade planning critic", config_text)
            self.assertIn("multi_agent = true", config_text)

            manifest = json.loads((data_dir / "manifest.json").read_text(encoding="utf-8"))
            backup_targets = {entry["target"] for entry in manifest["entries"] if entry.get("backup")}
            self.assertIn(str(codex_dir / "AGENTS.md"), backup_targets)
            self.assertIn(str(codex_dir / "config.toml"), backup_targets)
            self.assertIn(str(agents_dir / "plan_critic.toml"), backup_targets)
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
            self.assertEqual((agents_dir / "plan_critic.toml").read_text(encoding="utf-8"), original_plan_critic)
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


if __name__ == "__main__":
    unittest.main()
