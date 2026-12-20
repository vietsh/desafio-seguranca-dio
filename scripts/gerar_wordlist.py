#!/usr/bin/env python3
"""Gerador didático de wordlist customizada para testes em laboratório isolado.

Uso:
    python3 scripts/gerar_wordlist.py --base msfadmin admin lab --output wordlists/custom_passwords.txt
"""

import argparse
from pathlib import Path

SUFIXOS_PADRAO = ["", "123", "1234", "2025", "2026", "!", "@123", "_01"]
LEET_MAP = str.maketrans({"a": "@", "e": "3", "i": "1", "o": "0", "s": "$"})


def gerar_variacoes(palavras_base: list[str], sufixos: list[str]) -> list[str]:
    resultado: set[str] = set()
    for palavra in palavras_base:
        p = palavra.strip()
        if not p:
            continue
        formas = {p.lower(), p.capitalize(), p.upper(), p.lower().translate(LEET_MAP)}
        for forma in formas:
            for sufixo in sufixos:
                resultado.add(f"{forma}{sufixo}")
    return sorted(resultado)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Gera uma wordlist simples para uso exclusivo em laboratório autorizado."
    )
    parser.add_argument(
        "--base",
        nargs="+",
        required=True,
        help="Palavras-base separadas por espaço (ex.: admin msfadmin empresa).",
    )
    parser.add_argument(
        "--output",
        default="wordlists/custom_passwords.txt",
        help="Caminho do arquivo de saída (padrão: wordlists/custom_passwords.txt).",
    )
    args = parser.parse_args()

    combinacoes = gerar_variacoes(args.base, SUFIXOS_PADRAO)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(combinacoes) + "\n", encoding="utf-8")
    print(f"[OK] {len(combinacoes)} entradas salvas em: {out_path}")


if __name__ == "__main__":
    main()
