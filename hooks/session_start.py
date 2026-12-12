#!/usr/bin/env python3
"""
Antigravity SessionStart Hook — Dev Harness v2.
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
                        "Dev Harness v2 ativo. Fluxo obrigatório: "
                        "bootstrap-projeto (se novo) -> orquestracao (models.config.json) -> "
                        "investigacao (checar knowledge/ e blast radius) -> desenvolvimento + testes unitários -> "
                        "testes-browser (se web/UI) -> deslop -> code-review multi-agente -> git-commit -> aprendizado. "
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
