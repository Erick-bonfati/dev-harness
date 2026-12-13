#!/usr/bin/env python3
"""
Sensor determinístico da skill `handoff`.

Valida diretamente no disco (`.harness-state/HANDOFF.md`):
1. Frontmatter YAML válido com campos obrigatórios:
   seq (inteiro >= 1), stage válido, updated_at, project, status válido.
2. Todas as 5 seções obrigatórias presentes e com conteúdo real:
   - ## Contrato e Critério de Aceite
   - ## O que Foi Feito Nesta Etapa
   - ## Evidência Bruta Verificada
   - ## Próximo Passo Exato
   - ## Riscos Abertos e Decisões Pendentes
3. Guardrail básico anti-vazamento de segredos no arquivo de handoff.

Retorna recibo JSON em stdout e exit code 0 (PASS) ou 1 (FAIL).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = ("seq", "stage", "updated_at", "project", "status")
VALID_STAGES = {
    "bootstrap",
    "investigation",
    "development",
    "testing",
    "browser-testing",
    "deslop",
    "code-review",
    "git-commit",
    "done",
}
VALID_STATUSES = {
    "ready_for_next_stage",
    "blocked_needs_human",
    "ambiguous_verify_destination",
}
REQUIRED_SECTIONS = (
    "## Contrato e Critério de Aceite",
    "## O que Foi Feito Nesta Etapa",
    "## Evidência Bruta Verificada",
    "## Próximo Passo Exato",
    "## Riscos Abertos e Decisões Pendentes",
)
SECRET_PATTERNS = (
    (re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "Chave privada detectada"),
    (re.compile(r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b"), "Possível token GitHub detectado"),
    (re.compile(r"\bsk-[A-Za-z0-9]{20,}\b"), "Possível API key (sk-...) detectada"),
    (re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"), "Possível Google API key detectada"),
)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if len(lines) < 3 or lines[0].strip() != "---":
        return {}, text

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break

    if end_idx is None:
        return {}, text

    meta: dict[str, str] = {}
    for line in lines[1:end_idx]:
        if ":" not in line or line.startswith((" ", "\t", "-")):
            continue
        key, raw_val = line.split(":", 1)
        meta[key.strip()] = raw_val.strip().strip('"').strip("'")

    body = "\n".join(lines[end_idx + 1 :])
    return meta, body


def extract_section_content(body: str, heading: str) -> str | None:
    lines = body.splitlines()
    start = None
    for idx, line in enumerate(lines):
        if line.strip() == heading:
            start = idx + 1
            break
    if start is None:
        return None

    collected: list[str] = []
    for line in lines[start:]:
        if line.startswith("## "):
            break
        if line.strip():
            collected.append(line.strip())
    return "\n".join(collected)


def validate_handoff(handoff_path: Path) -> dict[str, object]:
    resolved = handoff_path.resolve()
    errors: list[str] = []

    if not resolved.exists() or not resolved.is_file():
        return {
            "status": "FAIL",
            "path": str(resolved),
            "errors": ["Arquivo HANDOFF.md não encontrado no destino."],
        }

    text = resolved.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)

    if not meta:
        errors.append("Frontmatter YAML ausente ou malformado.")

    for field in REQUIRED_FIELDS:
        if not meta.get(field):
            errors.append(f"Campo obrigatório ausente ou vazio no frontmatter: '{field}'.")

    seq_num: int | None = None
    raw_seq = meta.get("seq", "")
    if raw_seq:
        if raw_seq.isdigit() and int(raw_seq) >= 1:
            seq_num = int(raw_seq)
        else:
            errors.append(f"Campo 'seq' inválido ('{raw_seq}'): esperado inteiro >= 1.")

    stage = meta.get("stage", "")
    if stage and stage not in VALID_STAGES:
        errors.append(
            f"Campo 'stage' inválido ('{stage}'): esperado um de {sorted(VALID_STAGES)}."
        )

    handoff_status = meta.get("status", "")
    if handoff_status and handoff_status not in VALID_STATUSES:
        errors.append(
            f"Campo 'status' inválido ('{handoff_status}'): esperado um de {sorted(VALID_STATUSES)}."
        )

    for heading in REQUIRED_SECTIONS:
        content = extract_section_content(body, heading)
        if content is None:
            errors.append(f"Seção obrigatória ausente: '{heading}'.")
        elif not content:
            errors.append(f"Seção obrigatória vazia: '{heading}'.")

    for pattern, label in SECRET_PATTERNS:
        if pattern.search(text):
            errors.append(f"Guardrail de segurança: {label} no arquivo de handoff.")

    if errors:
        return {
            "status": "FAIL",
            "seq": seq_num,
            "stage": stage or None,
            "path": str(resolved),
            "errors": errors,
        }

    return {
        "status": "PASS",
        "seq": seq_num,
        "stage": stage,
        "handoff_status": handoff_status,
        "path": str(resolved),
        "receipt": f"handoff:seq-{seq_num}:{stage}:ok",
    }


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(
            json.dumps(
                {
                    "status": "FAIL",
                    "errors": ["Uso: check_handoff.py <caminho-do-HANDOFF.md>"],
                },
                ensure_ascii=False,
            )
        )
        return 1

    result = validate_handoff(Path(argv[1]))
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
