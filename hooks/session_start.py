#!/usr/bin/env python3
"""
Antigravity SessionStart Hook — Dev Harness (em desenvolvimento).
Injeta lembrete curto no início da sessão sobre o fluxo obrigatório e base de aprendizados.
"""

from __future__ import annotations

import json
import sys


def main() -> int:
    _ = sys.stdin.read()
    output = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": (
                        "Dev Harness ativo (em desenvolvimento). Fluxo obrigatório: "
                        "project-bootstrap (se novo) -> orchestration (models.config.json) -> "
                        "investigation (checar knowledge/ e blast radius) -> development + testing -> "
                        "browser-testing (se web/UI) -> deslop -> code-review multi-agente -> git-commit -> learning. "
                        "Projetos desenvolvidos: código, DB e comentários sempre em inglês (comentários objetivos em blocos complexos). "
                        "Commit/push são bloqueados por hook sem deslop + code-review carimbados."
                    )
                }
            }
        ]
    }
    sys.stdout.write(json.dumps(output, ensure_ascii=False) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
