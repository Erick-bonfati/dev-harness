import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CLAUDE_DIR = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(CLAUDE_DIR / "scripts"), str(CLAUDE_DIR / "hooks"), str(CLAUDE_DIR)]

import harness  # noqa: E402
import install  # noqa: E402
import pre_tool_guard as guard  # noqa: E402


class RepoTestCase(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "my project"
        self.repo.mkdir()
        self.git("init", "-q")
        self.git("config", "user.name", "t")
        self.git("config", "user.email", "t@example.com")
        self.write("harness.config.json", "{}")
        self.write("app.py", "a = 1\n")
        self.git("add", "-A")
        self.git("commit", "-qm", "init")

    def git(self, *args):
        subprocess.run(["git", "-C", str(self.repo), *args], check=True, capture_output=True)

    def write(self, name, text):
        (self.repo / name).write_text(text, encoding="utf-8")

    def stamp(self):
        for stage in harness.STAGES:
            harness.cmd_pass(stage, str(self.repo))

    def decision(self, command):
        result = guard.decide(command, self.repo)
        return result[0] if result else None


class GateTest(RepoTestCase):
    def test_commit_without_stamps_is_denied(self):
        self.write("app.py", "a = 2\n")
        self.assertEqual(self.decision('git commit -m "x"'), "deny")

    def test_staging_after_stamp_keeps_approval(self):
        self.write("app.py", "a = 2\n")
        self.write("new.py", "b = 1\n")
        self.stamp()
        self.git("add", "app.py", "new.py")
        self.assertIsNone(self.decision('git commit -m "x"'))

    def test_second_atomic_commit_keeps_approval(self):
        self.write("app.py", "a = 2\n")
        self.write("new.py", "b = 1\n")
        self.stamp()
        self.git("add", "app.py")
        self.git("commit", "-qm", "one")
        self.git("add", "new.py")
        self.assertIsNone(self.decision('git commit -m "two"'))

    def test_edit_after_stamp_expires_it(self):
        self.write("app.py", "a = 2\n")
        self.stamp()
        self.write("app.py", "a = 3\n")
        self.assertEqual(self.decision('git commit -m "x"'), "deny")

    def test_stale_staged_content_is_denied(self):
        self.write("app.py", "a = 2\n")
        self.git("add", "app.py")
        self.write("app.py", "a = 3\n")
        self.stamp()
        self.assertEqual(self.decision('git commit -m "x"'), "deny")

    def test_state_dir_is_ignored_and_real_index_untouched(self):
        self.write("new.py", "b = 1\n")
        self.stamp()
        status = harness.git(self.repo, "status", "--porcelain")
        self.assertEqual(status.split(), ["??", "new.py"])

    def test_unmanaged_repo_is_not_gated(self):
        (self.repo / "harness.config.json").unlink()
        self.assertIsNone(self.decision('git commit -m "x"'))

    def test_other_directory_forms_reach_the_repo(self):
        outside = self.repo.parent
        for command in (
            f'cd "{self.repo}" && git commit -m x',
            f'git -C "{self.repo}" commit -m x',
            f"Set-Location '{self.repo}'; git commit -m x",
        ):
            with self.subTest(command=command):
                self.assertEqual(guard.decide(command, outside)[0], "deny")


class GuardrailTest(RepoTestCase):
    def test_hook_bypass_is_denied(self):
        self.stamp()
        for command in ("git commit --no-verify -m x", "git commit -nm x", "git -c a=b commit -n"):
            with self.subTest(command=command):
                self.assertEqual(self.decision(command), "deny")

    def test_flags_inside_messages_are_not_flags(self):
        self.stamp()
        for command in (
            'git commit -m "docs: explain --no-verify -n"',
            "git commit -F - <<'EOF'\ndon't use --no-verify\nEOF",
            "git commit -m @'\ndon't -n\n'@",
            "git commit -mnew",
        ):
            with self.subTest(command=command):
                self.assertIsNone(self.decision(command))

    def test_forced_push_is_denied(self):
        for command in (
            "git push --force",
            "git push -uf origin main",
            "git push origin +main",
            "git push --force-with-lease",
            'bash -c "git push -f"',
        ):
            with self.subTest(command=command):
                self.assertEqual(self.decision(command), "deny")

    def test_plain_push_asks(self):
        self.assertEqual(self.decision("git status; git push origin main"), "ask")

    def test_unrelated_commands_have_no_opinion(self):
        for command in ("git status", 'echo "git push"', "git log --grep=commit"):
            with self.subTest(command=command):
                self.assertIsNone(self.decision(command))

    def test_hook_process_protocol(self):
        payload = {"tool_name": "PowerShell", "tool_input": {"command": "git push"}, "cwd": str(self.repo)}
        proc = subprocess.run(
            [sys.executable, str(CLAUDE_DIR / "hooks" / "pre_tool_guard.py")],
            input=json.dumps(payload).encode(),
            capture_output=True,
            check=True,
        )
        output = json.loads(proc.stdout)["hookSpecificOutput"]
        self.assertEqual(output["permissionDecision"], "ask")


class InstallTest(unittest.TestCase):
    def test_install_preserves_user_config_and_uninstall_restores_it(self):
        with tempfile.TemporaryDirectory() as tmp:
            config = Path(tmp)
            original = {"model": "sonnet", "permissions": {"allow": ["Bash(ls:*)"]}}
            (config / "settings.json").write_text(json.dumps(original), encoding="utf-8")
            (config / "CLAUDE.md").write_text("my notes\n", encoding="utf-8")
            values = {"PYTHON": "python", "HARNESS_HOME": "H", "REPO": "R", "OFFERS_DIR": "O"}

            install.Installer(config, False).run(True, True, values)
            install.Installer(config, False).run(True, True, values)
            settings = json.loads((config / "settings.json").read_text(encoding="utf-8"))
            self.assertEqual(len(settings["hooks"]["PreToolUse"]), 1)
            self.assertEqual(settings["model"], "sonnet")
            installed = list((config / "skills").rglob("*.md")) + list((config / "agents").glob("*.md"))
            self.assertFalse([f for f in installed if "{{PYTHON}}" in f.read_text(encoding="utf-8")])
            self.assertEqual((config / "CLAUDE.md").read_text(encoding="utf-8").count("@dev-harness"), 1)

            install.Installer(config, False).run(False, True, values)
            self.assertEqual(json.loads((config / "settings.json").read_text(encoding="utf-8")), original)
            self.assertEqual((config / "CLAUDE.md").read_text(encoding="utf-8"), "my notes\n")
            self.assertFalse((config / "agents").exists())


if __name__ == "__main__":
    unittest.main()
