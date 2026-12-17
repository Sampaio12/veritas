"""Testes do scripts/veritas_log.py — sem dependências além do pytest."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import veritas_log as vl


def _add(caminho, grau="VERIFICADO", **kw):
    base = dict(
        afirmacao="A campanha termina dia 27",
        classificacao="fato verificável",
        fonte_primaria="página oficial da campanha",
        grau=grau,
        acao_tomada="publicado com a data confirmada",
        data="2026-12-17",
    )
    base.update(kw)
    return vl.adicionar_entrada(caminho, **base)


def test_adicionar_entrada_valida(tmp_path):
    reg = tmp_path / "verificacoes.csv"
    entrada = _add(reg)
    assert entrada["grau"] == "VERIFICADO"
    linhas = vl.carregar_entradas(reg)
    assert len(linhas) == 1
    assert linhas[0]["afirmacao"] == "A campanha termina dia 27"
    assert linhas[0]["data"] == "2026-12-17"


def test_grau_sem_acento_e_normalizado(tmp_path):
    reg = tmp_path / "verificacoes.csv"
    entrada = _add(reg, grau="nao_verificado")
    assert entrada["grau"] == "NÃO VERIFICADO"


def test_rejeita_grau_invalido(tmp_path):
    reg = tmp_path / "verificacoes.csv"
    with pytest.raises(ValueError):
        _add(reg, grau="QUASE VERIFICADO")
    with pytest.raises(ValueError):
        _add(reg, grau="CERTEZA")
    # Nada foi gravado: a validação acontece antes da escrita.
    assert vl.carregar_entradas(reg) == []


def test_rejeita_campo_vazio(tmp_path):
    reg = tmp_path / "verificacoes.csv"
    with pytest.raises(ValueError):
        _add(reg, fonte_primaria="  ")


def test_resumo_correto(tmp_path):
    reg = tmp_path / "verificacoes.csv"
    _add(reg, grau="VERIFICADO")
    _add(reg, grau="VERIFICADO", afirmacao="Outra afirmação")
    _add(reg, grau="PARCIAL", afirmacao="Terceira")
    _add(reg, grau="REFUTADO", afirmacao="Quarta")
    _add(reg, grau="NÃO VERIFICADO", afirmacao="Quinta")
    r = vl.resumo(reg)
    assert r["total"] == 5
    assert r["por_grau"] == {
        "VERIFICADO": 2,
        "PARCIAL": 1,
        "NÃO VERIFICADO": 1,
        "REFUTADO": 1,
    }
    assert r["rebaixadas_ou_refutadas"] == 3
    assert r["taxa_rebaixamento"] == pytest.approx(0.6)


def test_resumo_registro_inexistente(tmp_path):
    r = vl.resumo(tmp_path / "nao-existe.csv")
    assert r["total"] == 0
    assert r["taxa_rebaixamento"] == 0.0
