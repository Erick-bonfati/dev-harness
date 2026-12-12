#!/usr/bin/env python3
"""
Verificador determinístico de traduções (i18n) para arquivos JSON.

Suporta dois layouts comuns:
  1. Arquivos planos: locales/pt-BR.json, locales/en-US.json
  2. Pastas por idioma: locales/pt-BR/common.json, locales/en-US/common.json

Verifica:
  - Chaves faltantes ou extras em relação ao idioma base
  - Strings vazias
  - Consistência de placeholders ({var}, {{var}}, %s, %d, ${var})

Uso:
  python3 check_i18n.py <locales_dir> [--base <locale>]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

PLACEHOLDER_PATTERN = re.compile(
    r"(\{\{\s*[a-zA-Z0-9_.-]+\s*\}\}|\{[a-zA-Z0-9_.-]+\}|\$\{[a-zA-Z0-9_.-]+\}|%[sdif])"
)


def flatten_json(data: Any, prefix: str = "") -> dict[str, Any]:
    items: dict[str, Any] = {}
    if isinstance(data, dict):
        for key, value in data.items():
            full_key = f"{prefix}.{key}" if prefix else str(key)
            if isinstance(value, dict):
                items.update(flatten_json(value, full_key))
            else:
                items[full_key] = value
    return items


def load_locale_tree(locales_dir: Path) -> dict[str, dict[str, Any]]:
    locales: dict[str, dict[str, Any]] = {}

    json_files = sorted(locales_dir.glob("*.json"))
    if json_files:
        for file_path in json_files:
            locale = file_path.stem
            with file_path.open("r", encoding="utf-8") as fh:
                locales[locale] = flatten_json(json.load(fh))
        return locales

    subdirs = sorted(p for p in locales_dir.iterdir() if p.is_dir())
    for subdir in subdirs:
        locale_data: dict[str, Any] = {}
        for file_path in sorted(subdir.rglob("*.json")):
            namespace = file_path.relative_to(subdir).with_suffix("").as_posix().replace("/", ".")
            with file_path.open("r", encoding="utf-8") as fh:
                locale_data.update(flatten_json(json.load(fh), prefix=namespace))
        if locale_data:
            locales[subdir.name] = locale_data

    return locales


def extract_placeholders(value: Any) -> list[str]:
    if not isinstance(value, str):
        return []
    return sorted(PLACEHOLDER_PATTERN.findall(value))


def validate_locales(locales: dict[str, dict[str, Any]], base_locale: str | None) -> list[str]:
    errors: list[str] = []
    if len(locales) < 2:
        return errors

    if base_locale is None:
        base_locale = next(iter(locales))
    elif base_locale not in locales:
        return [f"Idioma base '{base_locale}' não encontrado. Disponíveis: {', '.join(locales.keys())}"]

    base_map = locales[base_locale]
    base_keys = set(base_map.keys())

    for key, val in base_map.items():
        if isinstance(val, str) and not val.strip():
            errors.append(f"[{base_locale}] Valor vazio na chave '{key}'")

    for locale, target_map in locales.items():
        if locale == base_locale:
            continue

        target_keys = set(target_map.keys())
        missing = sorted(base_keys - target_keys)
        extra = sorted(target_keys - base_keys)

        for key in missing:
            errors.append(f"[{locale}] Chave faltando: '{key}' (existe em '{base_locale}')")
        for key in extra:
            errors.append(f"[{locale}] Chave extra não presente em '{base_locale}': '{key}'")

        for key in sorted(base_keys & target_keys):
            val = target_map[key]
            if isinstance(val, str) and not val.strip():
                errors.append(f"[{locale}] Valor vazio na chave '{key}'")
            base_ph = extract_placeholders(base_map[key])
            target_ph = extract_placeholders(val)
            if base_ph != target_ph:
                errors.append(
                    f"[{locale}] Placeholders divergentes em '{key}': "
                    f"esperado {base_ph} ({base_locale}), encontrado {target_ph}"
                )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida paridade de chaves e placeholders em arquivos i18n JSON.")
    parser.add_argument("locales_dir", help="Diretório contendo os arquivos ou pastas de tradução.")
    parser.add_argument("--base", default=None, help="Código do idioma base (ex.: pt-BR).")
    args = parser.parse_args()

    locales_dir = Path(args.locales_dir)
    if not locales_dir.exists() or not locales_dir.is_dir():
        print(f"[ERRO] Diretório de traduções não encontrado: {locales_dir}", file=sys.stderr)
        return 1

    try:
        locales = load_locale_tree(locales_dir)
    except json.JSONDecodeError as exc:
        print(f"[ERRO] JSON inválido em {locales_dir}: {exc}", file=sys.stderr)
        return 1

    if not locales:
        print(f"[AVISO] Nenhum arquivo JSON de tradução encontrado em {locales_dir}.")
        return 0

    errors = validate_locales(locales, args.base)
    if errors:
        print(f"[FAIL] {len(errors)} problema(s) encontrado(s) em i18n ({locales_dir}):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"[PASS] i18n OK — {len(locales)} idioma(s) validado(s): {', '.join(locales.keys())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
