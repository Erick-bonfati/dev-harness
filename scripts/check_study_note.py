#!/usr/bin/env python3
"""
Sensor determinístico da skill `study-note`.

Verifica diretamente no destino (`knowledge/estudos/<source_id>.md`):
1. Escopo: o arquivo está dentro de `knowledge/estudos/`.
2. Frontmatter YAML válido com campos obrigatórios de memória durável:
   source_id, fonte, data (YYYY-MM-DD), escopo, revisar_quando.
3. Consistência de chave: nome do arquivo == `<source_id>.md`.
4. Seções obrigatórias presentes e com conteúdo real:
   - ## Resumo em 3 Bullets
   - ## O que Muda no Meu Harness
   - ## Ações Práticas
5. Idempotência no destino: exatamente 1 arquivo em `knowledge/estudos/`
   carrega esse `source_id` (zero duplicatas).

Retorna recibo JSON em stdout e exit code 0 (PASS) ou 1 (FAIL).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_FIELDS = ("source_id", "fonte", "data", "escopo", "revisar_quando")
REQUIRED_SECTIONS = (
    "## Resumo em 3 Bullets",
    "## O que Muda no Meu Harness",
    "## Ações Práticas",
)
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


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
        val = raw_val.strip().strip('"').strip("'")
        meta[key.strip()] = val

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


def validate_study_note(note_path: Path, studies_dir: Path) -> dict[str, object]:
    errors: list[str] = []
    resolved_note = note_path.resolve()
    resolved_dir = studies_dir.resolve()

    if not resolved_note.exists() or not resolved_note.is_file():
        return {
            "status": "FAIL",
            "path": str(resolved_note),
            "errors": ["Arquivo não encontrado no destino."],
        }

    if not resolved_note.is_relative_to(resolved_dir):
        errors.append(
            f"Fora de escopo: nota deve estar dentro de {resolved_dir}."
        )

    text = resolved_note.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(text)

    if not meta:
        errors.append("Frontmatter YAML ausente ou malformado.")

    for field in REQUIRED_FIELDS:
        if not meta.get(field):
            errors.append(f"Campo obrigatório ausente ou vazio no frontmatter: '{field}'.")

    source_id = meta.get("source_id", "")
    if source_id and not SLUG_RE.match(source_id):
        errors.append(
            f"source_id inválido ('{source_id}'): use kebab-case (a-z, 0-9 e hífen)."
        )

    if source_id and resolved_note.stem != source_id:
        errors.append(
            f"Nome do arquivo ('{resolved_note.name}') diverge do source_id ('{source_id}.md')."
        )

    date_val = meta.get("data", "")
    if date_val and not DATE_RE.match(date_val):
        errors.append(f"Campo 'data' inválido ('{date_val}'): esperado YYYY-MM-DD.")

    for heading in REQUIRED_SECTIONS:
        content = extract_section_content(body, heading)
        if content is None:
            errors.append(f"Seção obrigatória ausente: '{heading}'.")
        elif not content:
            errors.append(f"Seção obrigatória vazia: '{heading}'.")

    matching_files: list[str] = []
    if source_id and resolved_dir.exists():
        for md_file in sorted(resolved_dir.glob("*.md")):
            other_meta, _ = parse_frontmatter(md_file.read_text(encoding="utf-8"))
            if other_meta.get("source_id") == source_id:
                matching_files.append(md_file.name)

    if source_id and len(matching_files) != 1:
        errors.append(
            f"Violação de idempotência: encontrados {len(matching_files)} arquivos para "
            f"source_id '{source_id}' ({matching_files}). Esperado: 1."
        )

    if errors:
        return {
            "status": "FAIL",
            "source_id": source_id or None,
            "path": str(resolved_note),
            "destination_count": len(matching_files),
            "errors": errors,
        }

    return {
        "status": "PASS",
        "source_id": source_id,
        "path": str(resolved_note),
        "destination_count": len(matching_files),
        "receipt": f"study-note:{source_id}:ok",
    }


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(
            json.dumps(
                {
                    "status": "FAIL",
                    "errors": ["Uso: check_study_note.py <caminho-da-nota.md> [dir-estudos]"],
                },
                ensure_ascii=False,
            )
        )
        return 1

    note_path = Path(argv[1])
    studies_dir = (
        Path(argv[2])
        if len(argv) >= 3
        else Path(__file__).resolve().parent.parent / "knowledge" / "estudos"
    )
    result = validate_study_note(note_path, studies_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
