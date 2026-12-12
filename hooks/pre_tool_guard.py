#!/usr/bin/env python3
"""
Antigravity PreToolUse Hook — Dev Harness Guardrail.

Recebe payload JSON (camelCase) via stdin e retorna decisão JSON via stdout:
  - Bloqueia (deny) comandos destrutivos: git commit --no-verify, git push --force / -f
  - Bloqueia (deny) git commit em projetos sob o harness (com harness.config.json ou
    PROJECT_CONTEXT.md) caso deslop + code-review não estejam carimbados e válidos
    para o fingerprint atual do diff.
  - Exige confirmação humana explícita (force_ask) para qualquer git push.
"""

from __future__ import annotations

import hashlib
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path


def respond(decision: str, reason: str = "") -> int:
    payload: dict[str, str] = {"decision": decision}
    if reason:
        payload["reason"] = reason
    sys.stdout.write(json.dumps(payload, ensure_ascii=False) + "\n")
    return 0


def compute_fingerprint(repo: Path) -> str:
    def run_git(*args: str) -> bytes:
        proc = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            check=False,
        )
        return proc.stdout

    h = hashlib.sha256()
    h.update(b"HEAD:")
    h.update(run_git("rev-parse", "HEAD"))
    h.update(b"\nSTAGED:")
    h.update(run_git("diff", "--cached", "--", ".", ":(exclude).harness-state"))
    h.update(b"\nUNSTAGED:")
    h.update(run_git("diff", "--", ".", ":(exclude).harness-state"))

    untracked = run_git(
        "ls-files", "--others", "--exclude-standard", "--", ".", ":(exclude).harness-state"
    ).decode("utf-8", errors="replace").splitlines()

    for rel in sorted(untracked):
        p = repo / rel
        if p.is_file():
            h.update(f"\nUNTRACKED:{rel}\n".encode("utf-8"))
            h.update(p.read_bytes())

    return h.hexdigest()


def detect_repo_root(cmd: str, cwd: str) -> Path | None:
    candidate = Path(cwd) if cwd else Path.cwd()

    # Tenta detectar 'cd <dir>' ou 'git -C <dir>' no comando
    cd_match = re.search(r"\bcd\s+([^\s;&|]+)", cmd)
    if cd_match:
        raw = cd_match.group(1).strip("\"'")
        p = Path(raw).expanduser()
        if not p.is_absolute():
            p = candidate / p
        if p.exists():
            candidate = p

    git_c_match = re.search(r"\bgit\s+-C\s+([^\s;&|]+)", cmd)
    if git_c_match:
        raw = git_c_match.group(1).strip("\"'")
        p = Path(raw).expanduser()
        if not p.is_absolute():
            p = candidate / p
        if p.exists():
            candidate = p

    proc = subprocess.run(
        ["git", "-C", str(candidate), "rev-parse", "--show-toplevel"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return None
    return Path(proc.stdout.strip())


def is_harness_managed(repo: Path) -> bool:
    return (
        (repo / "harness.config.json").exists()
        or (repo / "PROJECT_CONTEXT.md").exists()
        or (repo / ".harness-state").exists()
    )


def verify_review_gate(repo: Path) -> tuple[bool, str]:
    state_file = repo / ".harness-state" / "review_gate.json"
    if not state_file.exists():
        return (
            False,
            "GATE BLOQUEADO: execute as skills obrigatórias 'deslop' e 'code-review' e "
            "carimbe ambas com scripts/mark_gate.sh antes de commitar.",
        )

    try:
        data = json.loads(state_file.read_text(encoding="utf-8"))
    except Exception:
        return False, "GATE BLOQUEADO: .harness-state/review_gate.json está inválido."

    stages = data.get("stages", {})
    current_fp = compute_fingerprint(repo)
    problems: list[str] = []

    for stage in ("deslop", "code-review"):
        info = stages.get(stage)
        if not info or info.get("status") != "passed":
            problems.append(f"{stage} não aprovado")
        elif info.get("fingerprint") != current_fp:
            problems.append(f"{stage} expirado (código alterado após aprovação)")

    if problems:
        return (
            False,
            "GATE BLOQUEADO (Dev Harness): "
            + "; ".join(problems)
            + ". Execute as etapas pendentes e carimbe com scripts/mark_gate.sh.",
        )

    return True, ""


def main() -> int:
    try:
        raw = sys.stdin.read()
        payload = json.loads(raw) if raw.strip() else {}
    except Exception:
        return respond("allow")

    tool_call = payload.get("toolCall") or {}
    if tool_call.get("name") != "run_command":
        return respond("allow")

    args = tool_call.get("args") or {}
    cmd = str(args.get("CommandLine") or "")
    cwd = str(payload.get("cwd") or "")

    # 1. Bloqueio rígido contra bypass de hooks e force push
    if re.search(r"\bgit\b.*\bcommit\b.*--no-verify\b", cmd):
        return respond("deny", "GUARDRAIL (Dev Harness): proibido usar 'git commit --no-verify'.")

    if re.search(r"\bgit\b.*\bpush\b.*(\s--force\b|\s-f\b|\s--force-with-lease\b)", cmd):
        return respond("deny", "GUARDRAIL (Dev Harness): proibido usar 'git push --force' / '-f'.")

    # 2. Gate obrigatório de deslop + code-review antes de git commit em projetos sob o harness
    if re.search(r"\bgit\b(?:\s+-C\s+\S+)?\s+commit\b", cmd):
        repo = detect_repo_root(cmd, cwd)
        if repo and is_harness_managed(repo):
            ok, msg = verify_review_gate(repo)
            if not ok:
                return respond("deny", msg)

    # 3. Aprovação humana obrigatória para qualquer git push
    if re.search(r"\bgit\b(?:\s+-C\s+\S+)?\s+push\b", cmd):
        return respond(
            "force_ask",
            "GUARDRAIL (Dev Harness): 'git push' exige confirmação explícita do usuário "
            "(verifique se deslop, code-review e testes passaram).",
        )

    return respond("allow")


if __name__ == "__main__":
    raise SystemExit(main())
