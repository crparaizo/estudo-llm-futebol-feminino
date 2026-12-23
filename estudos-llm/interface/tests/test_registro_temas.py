"""Testes do registro dos 16 temas (sem chamar o Ollama)."""

from __future__ import annotations

import pytest

from interface_estudos.registro.registro_temas import TEMAS, obter

ESTRATEGIAS_VALIDAS = {"import", "subprocesso", "http"}


def test_tem_dezesseis_temas():
    assert len(TEMAS) == 16


def test_ordem_e_ids():
    ids = [tema.id for tema in TEMAS]
    assert ids == [f"{n:02d}" for n in range(1, 17)]


@pytest.mark.parametrize("tema", TEMAS, ids=[t.id for t in TEMAS])
def test_tema_bem_formado(tema):
    assert tema.titulo.strip(), "título não pode ser vazio"
    assert tema.caminho_resumo_md.exists(), f"resumo.md ausente: {tema.caminho_resumo_md}"
    assert tema.caminho_resumo_py.exists(), f"resumo.py ausente: {tema.caminho_resumo_py}"
    assert callable(tema.executor)
    assert tema.estrategia in ESTRATEGIAS_VALIDAS


def test_estrategias_especiais():
    assert obter("07").estrategia == "subprocesso"
    assert obter("12").estrategia == "http"
    assert obter("15").lento is True
    assert obter("13").usa_ollama is False


def test_obter_desconhecido_lanca():
    with pytest.raises(KeyError):
        obter("99")
