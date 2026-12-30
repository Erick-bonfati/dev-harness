#!/usr/bin/env python3
"""
Installs the Claude Code version of the Dev Harness into ~/.claude.

  python claude/install.py [--dry-run] [--uninstall] [--no-hooks]
                           [--config-dir DIR] [--offers-dir DIR]

Files are copied (no symlinks, so it works on Windows without admin rights) with
{{PYTHON}}, {{HARNESS_HOME}}, {{REPO}} and {{OFFERS_DIR}} resolved for this machine.
Run it again after changing the repository.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

SOURCE = Path(__file__).resolve().parent
REPO = SOURCE.parent
BLOCK_START = "<!-- dev-harness:start -->"
BLOCK_END = "<!-- dev-harness:end -->"
ASK_RULES = ["Bash(git push:*)", "PowerShell(git push:*)"]


def python_command() -> str:
    """'python' when it really runs, otherwise the interpreter running this installer."""
    found = shutil.which("python")
    if found and subprocess.run([found, "-c", ""], capture_output=True, check=False).returncode == 0:
        return "python"
    return f'"{Path(sys.executable).as_posix()}"'


def planned_files(config_dir: Path) -> dict[Path, Path]:
    """destination -> source, for everything the harness installs."""
    home = config_dir / "dev-harness"
    plan: dict[Path, Path] = {home / "CLAUDE.md": SOURCE / "CLAUDE.md"}

    def add_tree(source: Path, destination: Path) -> None:
        for file in sorted(source.rglob("*")):
            if file.is_file() and "__pycache__" not in file.parts:
                plan[destination / file.relative_to(source)] = file

    add_tree(REPO / "rules", home / "rules")
    add_tree(REPO / "templates", home / "templates")
    add_tree(SOURCE / "templates", home / "templates")
    add_tree(SOURCE / "hooks", home / "hooks")
    add_tree(SOURCE / "scripts", home / "scripts")
    for checker in (REPO / "scripts").glob("check_*.py"):
        plan[home / "scripts" / checker.name] = checker
    add_tree(SOURCE / "skills", config_dir / "skills")
    add_tree(SOURCE / "agents", config_dir / "agents")

    shared = REPO / "skills"
    plan[home / "skills-reference" / "reviewer-rubrics.md"] = (
        shared / "code-review" / "references" / "reviewer-rubrics.md"
    )
    plan[config_dir / "skills" / "orchestration" / "references" / "multi-agent-worktrees.md"] = (
        shared / "orchestration" / "references" / "multi-agent-worktrees.md"
    )
    return plan


def read_json(path: Path) -> dict:
    if not path.exists() or not path.read_text(encoding="utf-8-sig").strip():
        return {}
    return json.loads(path.read_text(encoding="utf-8-sig"))


def is_harness_hook(group: dict) -> bool:
    return any(
        "dev-harness/hooks/" in " ".join([h.get("command", ""), *h.get("args", [])]).replace("\\", "/")
        for h in group.get("hooks", [])
    )


def merge_settings(settings: dict, config_dir: Path, install: bool, hooks: bool) -> dict:
    """Adds or removes only the harness entries, keeping everything else the user configured."""
    result = json.loads(json.dumps(settings))
    all_hooks = result.setdefault("hooks", {})
    for event in list(all_hooks):
        all_hooks[event] = [g for g in all_hooks[event] if not is_harness_hook(g)]

    permissions = result.setdefault("permissions", {})
    ask = [rule for rule in permissions.get("ask", []) if rule not in ASK_RULES]

    if install and hooks:
        def command(script: str, timeout: int) -> dict:
            path = (config_dir / "dev-harness" / "hooks" / script).as_posix()
            return {
                "type": "command",
                "command": Path(sys.executable).as_posix(),
                "args": [path],
                "timeout": timeout,
            }

        all_hooks.setdefault("SessionStart", []).append({"hooks": [command("session_start.py", 10)]})
        all_hooks.setdefault("PreToolUse", []).append(
            {"matcher": "Bash|PowerShell", "hooks": [command("pre_tool_guard.py", 60)]}
        )
        ask += ASK_RULES

    permissions["ask"] = ask
    for container, key in ((permissions, "ask"), *((all_hooks, event) for event in list(all_hooks))):
        if not container[key]:
            del container[key]
    for key in ("hooks", "permissions"):
        if not result[key]:
            del result[key]
    return result


def merge_claude_md(current: str, install: bool) -> str:
    """Keeps the user's CLAUDE.md and manages a single import block inside it."""
    before, found, rest = current.partition(BLOCK_START)
    if found:
        _, _, after = rest.partition(BLOCK_END)
        current = before.rstrip() + "\n" + after.lstrip("\n")
    current = current.strip()
    if install:
        block = f"{BLOCK_START}\n@dev-harness/CLAUDE.md\n{BLOCK_END}"
        current = f"{current}\n\n{block}" if current else block
    return current + "\n" if current else ""


class Installer:
    def __init__(self, config_dir: Path, dry_run: bool):
        self.config_dir = config_dir
        self.dry_run = dry_run
        self.manifest_file = config_dir / "dev-harness" / "manifest.json"
        self.backup_dir = config_dir / "backups" / f"dev-harness-{time.strftime('%Y%m%d%H%M%S')}"
        self.owned = set(read_json(self.manifest_file).get("files", []))

    def backup(self, path: Path) -> None:
        target = self.backup_dir / path.relative_to(self.config_dir)
        print(f"[BACKUP] {path} -> {target}")
        if not self.dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(path, target)

    def write(self, path: Path, content: bytes) -> None:
        if not self.dry_run:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)

    def remove(self, path: Path) -> None:
        print(f"[REMOVE] {path}")
        if self.dry_run or not path.exists():
            return
        path.unlink()
        parent = path.parent
        while parent != self.config_dir and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent

    def update_user_file(self, path: Path, content: str) -> None:
        old = path.read_text(encoding="utf-8-sig") if path.exists() else ""
        if old == content:
            return
        if path.exists():
            self.backup(path)
        print(f"[UPDATE] {path}")
        self.write(path, content.encode("utf-8"))

    def run(self, install: bool, hooks: bool, values: dict[str, str]) -> None:
        settings_file = self.config_dir / "settings.json"
        # Parse before touching anything, so an invalid settings.json aborts cleanly.
        settings = read_json(settings_file)
        merged = merge_settings(settings, self.config_dir, install, hooks)

        plan = planned_files(self.config_dir) if install else {}
        relative = {path.relative_to(self.config_dir).as_posix() for path in plan}

        for destination, source in plan.items():
            text = source.read_text(encoding="utf-8")
            for placeholder, value in values.items():
                text = text.replace("{{" + placeholder + "}}", value)
            content = text.encode("utf-8")
            name = destination.relative_to(self.config_dir).as_posix()
            if destination.exists() and name not in self.owned and destination.read_bytes() != content:
                self.backup(destination)
            self.write(destination, content)

        for name in sorted(self.owned - relative):
            self.remove(self.config_dir / name)

        claude_md = self.config_dir / "CLAUDE.md"
        current = claude_md.read_text(encoding="utf-8-sig") if claude_md.exists() else ""
        self.update_user_file(claude_md, merge_claude_md(current, install))
        if merged != settings:
            self.update_user_file(settings_file, json.dumps(merged, indent=2, ensure_ascii=False) + "\n")

        if install:
            manifest = {"repo": REPO.as_posix(), "files": sorted(relative)}
            self.write(self.manifest_file, json.dumps(manifest, indent=2).encode("utf-8"))
            print(f"[OK] {len(plan)} arquivos em {self.config_dir}")
        else:
            if self.manifest_file.exists():
                self.remove(self.manifest_file)
            print("[OK] Dev Harness removido do Claude Code.")


def main() -> int:
    default_config = os.environ.get("CLAUDE_CONFIG_DIR") or str(Path.home() / ".claude")
    parser = argparse.ArgumentParser(description="Instala o Dev Harness no Claude Code.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--uninstall", action="store_true")
    parser.add_argument("--no-hooks", action="store_true")
    parser.add_argument("--config-dir", default=default_config)
    parser.add_argument("--offers-dir", default=str(Path.home() / "harness-ofertas"))
    args = parser.parse_args()

    config_dir = Path(args.config_dir).expanduser().resolve()
    values = {
        "PYTHON": python_command(),
        "HARNESS_HOME": (config_dir / "dev-harness").as_posix(),
        "REPO": REPO.as_posix(),
        "OFFERS_DIR": Path(args.offers_dir).expanduser().resolve().as_posix(),
    }
    installer = Installer(config_dir, args.dry_run)
    installer.run(install=not args.uninstall, hooks=not args.no_hooks, values=values)
    if args.dry_run:
        print("[DRY-RUN] Nada foi alterado.")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    raise SystemExit(main())
