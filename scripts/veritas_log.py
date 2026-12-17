#!/usr/bin/env python3
"""veritas_log.py — registro e medição de verificações da skill Veritas.

Sem dependências externas (somente biblioteca padrão).

Uso:
    python3 veritas_log.py add --registro ../registro/verificacoes.csv \
        --afirmacao "A campanha termina dia 27" \
        --classificacao "fato verificável" \
        --fonte "página oficial da campanha" \
        --grau VERIFICADO \
        --acao "publicado com a data confirmada"

    python3 veritas_log.py resumo --registro ../registro/verificacoes.csv

Graus oficiais (os únicos aceitos):
    VERIFICADO · PARCIAL · NÃO VERIFICADO · REFUTADO
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date
from pathlib import Path

CAMPOS = ["data", "afirmacao", "classificacao", "fonte_primaria", "grau", "acao_tomada"]

GRAUS = ("VERIFICADO", "PARCIAL", "NÃO VERIFICADO", "REFUTADO")

# Formas aceitas na entrada -> forma canônica gravada no registro.
_ALIASES = {
    "VERIFICADO": "VERIFICADO",
    "PARCIAL": "PARCIAL",
    "NAO VERIFICADO": "NÃO VERIFICADO",
    "NÃO VERIFICADO": "NÃO VERIFICADO",
    "NAO_VERIFICADO": "NÃO VERIFICADO",
    "REFUTADO": "REFUTADO",
}


def normalizar_grau(grau: str) -> str:
    """Valida o grau contra os 4 oficiais e devolve a forma canônica."""
    chave = " ".join(str(grau).strip().upper().replace("_", " ").split())
    if chave in _ALIASES:
        return _ALIASES[chave]
    raise ValueError(
        f"Grau inválido: {grau!r}. Graus oficiais: {', '.join(GRAUS)}."
    )


def _garantir_arquivo(caminho: Path) -> None:
    if not caminho.exists():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        with caminho.open("w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=CAMPOS).writeheader()


def adicionar_entrada(
    caminho,
    afirmacao: str,
    classificacao: str,
    fonte_primaria: str,
    grau: str,
    acao_tomada: str,
    data: str | None = None,
) -> dict:
    """Adiciona uma verificação ao registro. Levanta ValueError se inválida."""
    grau_canonico = normalizar_grau(grau)
    entrada = {
        "data": data or date.today().isoformat(),
        "afirmacao": afirmacao.strip(),
        "classificacao": classificacao.strip(),
        "fonte_primaria": fonte_primaria.strip(),
        "grau": grau_canonico,
        "acao_tomada": acao_tomada.strip(),
    }
    for campo in ("afirmacao", "classificacao", "fonte_primaria", "acao_tomada"):
        if not entrada[campo]:
            raise ValueError(f"Campo obrigatório vazio: {campo}")
    caminho = Path(caminho)
    _garantir_arquivo(caminho)
    with caminho.open("a", newline="", encoding="utf-8") as f:
        csv.DictWriter(f, fieldnames=CAMPOS).writerow(entrada)
    return entrada


def carregar_entradas(caminho) -> list[dict]:
    caminho = Path(caminho)
    if not caminho.exists():
        return []
    with caminho.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def resumo(caminho) -> dict:
    """Estatísticas do registro: contagem por grau e taxa de rebaixamento.

    'Rebaixada' = a afirmação NÃO sustentou ação no nível original
    (PARCIAL, NÃO VERIFICADO ou REFUTADO) — é a medida de quantas vezes
    a Veritas impediu que uma afirmação circulasse mais forte que a prova.
    """
    entradas = carregar_entradas(caminho)
    contagem = {g: 0 for g in GRAUS}
    for e in entradas:
        g = normalizar_grau(e["grau"])
        contagem[g] += 1
    total = len(entradas)
    rebaixadas = total - contagem["VERIFICADO"]
    return {
        "total": total,
        "por_grau": contagem,
        "rebaixadas_ou_refutadas": rebaixadas,
        "taxa_rebaixamento": (rebaixadas / total) if total else 0.0,
    }


def _cmd_add(args) -> int:
    try:
        entrada = adicionar_entrada(
            args.registro,
            afirmacao=args.afirmacao,
            classificacao=args.classificacao,
            fonte_primaria=args.fonte,
            grau=args.grau,
            acao_tomada=args.acao,
            data=args.data,
        )
    except ValueError as exc:
        print(f"ERRO: {exc}", file=sys.stderr)
        return 2
    print(f"Registrado: {entrada['data']} · {entrada['grau']} · {entrada['afirmacao']}")
    return 0


def _cmd_resumo(args) -> int:
    r = resumo(args.registro)
    print(f"Registro: {args.registro}")
    print(f"Total de verificações: {r['total']}")
    for g in GRAUS:
        print(f"  {g}: {r['por_grau'][g]}")
    print(f"Rebaixadas/refutadas (não sustentaram ação plena): "
          f"{r['rebaixadas_ou_refutadas']} ({r['taxa_rebaixamento']:.1%})")
    return 0


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description="Registro e medição da skill Veritas.")
    sub = p.add_subparsers(dest="comando", required=True)

    pa = sub.add_parser("add", help="adiciona uma verificação ao registro")
    pa.add_argument("--registro", required=True)
    pa.add_argument("--afirmacao", required=True)
    pa.add_argument("--classificacao", required=True)
    pa.add_argument("--fonte", required=True)
    pa.add_argument("--grau", required=True)
    pa.add_argument("--acao", required=True)
    pa.add_argument("--data", default=None, help="AAAA-MM-DD (padrão: hoje)")
    pa.set_defaults(func=_cmd_add)

    pr = sub.add_parser("resumo", help="estatísticas do registro")
    pr.add_argument("--registro", required=True)
    pr.set_defaults(func=_cmd_resumo)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
