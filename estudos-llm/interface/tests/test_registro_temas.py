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


# Mapeamento esperado de parametros_configuraveis por tema (conforme FEAT-001):
# só os campos com efeito real em cada tema. Trava regressão do mapeamento.
MAPEAMENTO_PARAMS = {
    "01": ["modelo", "temperature", "top_p", "num_ctx", "num_predict"],
    "02": ["modelo", "temperature", "top_p", "num_ctx", "num_predict"],
    "03": ["modelo", "temperature", "num_ctx"],
    "04": ["modelo", "temperature"],
    "05": [],
    "06": ["modelo", "temperature", "top_p", "num_ctx"],
    "07": [],
    "08": ["modelo", "temperature"],
    "09": ["modelo", "temperature"],
    "10": ["modelo", "temperature"],
    "11": ["modelo", "temperature"],
    "12": ["modelo", "temperature"],
    "13": [],
    "14": ["modelo", "temperature", "num_ctx"],
    "15": ["modelo", "temperature"],
    "16": ["modelo", "temperature", "num_ctx"],
}


@pytest.mark.parametrize("id_tema", sorted(MAPEAMENTO_PARAMS))
def test_parametros_configuraveis_por_tema(id_tema):
    esperado = MAPEAMENTO_PARAMS[id_tema]
    assert obter(id_tema).parametros_configuraveis == esperado


def test_tema_05_usa_ollama_sem_parametros():
    # Embeddings: usa o Ollama, mas não expõe parâmetros de geração.
    tema = obter("05")
    assert tema.usa_ollama is True
    assert tema.parametros_configuraveis == []


def test_temas_sem_ollama_sem_parametros():
    for id_tema in ("07", "13"):
        tema = obter(id_tema)
        assert tema.usa_ollama is False
        assert tema.parametros_configuraveis == []


def test_obter_desconhecido_lanca():
    with pytest.raises(KeyError):
        obter("99")
