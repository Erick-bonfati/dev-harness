#!/usr/bin/env python3
"""Claude Code SessionStart hook — stdout is added to the session context."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

REMINDER = (
    "Dev Harness ativo. Fluxo: project-bootstrap (projeto novo) -> orchestration -> "
    "investigation (knowledge/ + blast radius) -> development + testing -> browser-testing "
    "(se web/UI) -> deslop -> code-review -> git-commit -> learning. "
    "git commit é bloqueado sem deslop + code-review carimbados."
)


def main() -> int:
    try:
        payload = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    except ValueError:
        payload = {}
    cwd = Path(payload.get("cwd") or os.getcwd())

    lines = [REMINDER]
    if (cwd / ".harness-state" / "HANDOFF.md").exists():
        lines.append("Há um handoff salvo neste projeto (.harness-state/HANDOFF.md): use a skill handoff para retomar.")
    sys.stdout.buffer.write(("\n".join(lines) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
