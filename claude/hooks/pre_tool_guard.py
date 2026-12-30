#!/usr/bin/env python3
"""
Claude Code PreToolUse hook (Bash and PowerShell) — Dev Harness guardrail.

  - deny: git commit --no-verify / -n, forced git push
  - deny: git commit in harness-managed repos without valid deslop + code-review stamps
  - ask:  every other git push

Silence (exit 0, no output) leaves the normal permission flow untouched.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))

import harness  # noqa: E402

SEPARATORS = {";", "&", "&&", "||", "|", "(", ")", "\n"}
CHANGE_DIR = {"cd", "pushd", "set-location", "sl"}
SHELLS = {"bash", "sh", "zsh", "pwsh", "powershell", "cmd"}
GLOBAL_OPTIONS_WITH_VALUE = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}
HEREDOC = re.compile(r"<<-?\s*(['\"]?)(\w+)\1[^\n]*\n.*?^\s*\2\s*$", re.S | re.M)
HERE_STRING = re.compile(r"@(['\"])\r?\n.*?\r?\n\1@", re.S)


def emit(decision: str, reason: str) -> None:
    output = {
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": decision,
            "permissionDecisionReason": reason,
        }
    }
    sys.stdout.write(json.dumps(output) + "\n")


def split_commands(command: str) -> list[list[str]]:
    """Token lists for each simple command. Message bodies are dropped, quotes respected."""
    text = HEREDOC.sub("<<BODY", HERE_STRING.sub("BODY", command))
    text = re.sub(r"[\\`]\r?\n", " ", text)
    lexer = shlex.shlex(text, posix=True, punctuation_chars=";&|()\n")
    lexer.whitespace = " \t\r"
    lexer.whitespace_split = True
    # Backslashes are path separators on Windows, not escapes.
    lexer.escape = ""
    lexer.commenters = ""
    try:
        tokens = list(lexer)
    except ValueError:
        tokens = re.sub(r"([;&|()\n])", r" \1 ", text).replace('"', " ").replace("'", " ").split(" ")

    commands: list[list[str]] = [[]]
    for token in tokens:
        if token and (token in SEPARATORS or set(token) <= set(";&|()\n")):
            commands.append([])
        elif token:
            commands[-1].append(token)
    return [tokens for tokens in commands if tokens]


def resolve_dir(base: Path, raw: str) -> Path:
    if os.name == "nt":
        raw = re.sub(r"^/([a-zA-Z])(/|$)", r"\1:/", raw)
    path = Path(os.path.expandvars(raw)).expanduser()
    return path if path.is_absolute() else base / path


def program_name(token: str) -> str:
    return re.split(r"[\\/]", token)[-1].lower().removesuffix(".exe")


def git_invocations(command: str, cwd: Path) -> list[tuple[str, list[str], Path]]:
    """(subcommand, arguments, directory) for every git call inside the command line."""
    found: list[tuple[str, list[str], Path]] = []
    current = cwd
    for tokens in split_commands(command):
        head = program_name(tokens[0])
        if head in CHANGE_DIR:
            targets = [t for t in tokens[1:] if not t.startswith("-")]
            if targets:
                current = resolve_dir(current, targets[-1])
            continue
        if head in SHELLS:
            for token in tokens[1:]:
                if " " in token:
                    found += git_invocations(token, current)
        start = next((i for i, t in enumerate(tokens) if program_name(t) == "git"), None)
        if start is None:
            continue
        directory, index = current, start + 1
        while index < len(tokens) and tokens[index].startswith("-"):
            if tokens[index] in GLOBAL_OPTIONS_WITH_VALUE:
                if tokens[index] == "-C" and index + 1 < len(tokens):
                    directory = resolve_dir(directory, tokens[index + 1])
                index += 1
            index += 1
        if index < len(tokens):
            found.append((tokens[index], tokens[index + 1 :], directory))
    return found


def has_short_flag(args: list[str], flag: str, value_flags: str = "") -> bool:
    skip_next = False
    for arg in args:
        if skip_next:
            skip_next = False
            continue
        if arg == "--":
            break
        if not arg.startswith("-") or arg.startswith("--"):
            continue
        for position, letter in enumerate(arg[1:], start=1):
            if letter == flag:
                return True
            if letter in value_flags:
                skip_next = position == len(arg) - 1
                break
    return False


def bypasses_hooks(args: list[str]) -> bool:
    return "--no-verify" in args or has_short_flag(args, "n", value_flags="mFCct")


def is_forced_push(args: list[str]) -> bool:
    return (
        any(a.startswith(("--force", "+")) or a == "--mirror" for a in args)
        or has_short_flag(args, "f", value_flags="o")
    )


def commit_block_reason(directory: Path) -> str | None:
    repo = harness.repo_root(directory)
    if repo is None or not harness.is_harness_managed(repo):
        return None
    try:
        problems = harness.gate_problems(repo)
    except harness.HarnessError as error:
        problems = [str(error)]
    if not problems:
        return None
    return (
        "GATE BLOQUEADO (Dev Harness): " + "; ".join(problems) + ". Execute as skills "
        "'deslop' e 'code-review' e carimbe cada uma com harness.py pass <etapa>."
    )


def decide(command: str, cwd: Path) -> tuple[str, str] | None:
    ask = None
    for subcommand, args, directory in git_invocations(command, cwd):
        if subcommand == "commit":
            if bypasses_hooks(args):
                return "deny", "GUARDRAIL (Dev Harness): proibido 'git commit --no-verify' / '-n'."
            reason = commit_block_reason(directory)
            if reason:
                return "deny", reason
        elif subcommand == "push":
            if is_forced_push(args):
                return "deny", "GUARDRAIL (Dev Harness): proibido 'git push' forçado."
            ask = (
                "ask",
                "GUARDRAIL (Dev Harness): 'git push' exige sua confirmação "
                "(confira se testes, deslop e code-review passaram).",
            )
    return ask


def main() -> int:
    payload = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    command = str((payload.get("tool_input") or {}).get("command") or "")
    if "git" not in command.lower():
        return 0
    decision = decide(command, Path(payload.get("cwd") or os.getcwd()))
    if decision:
        emit(*decision)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as error:  # fail closed: exit code 2 blocks the tool call
        sys.stderr.write(f"Dev Harness guard falhou e bloqueou o comando: {error!r}\n")
        raise SystemExit(2)
