"""Testes da carga/validação do dataset JSONL (sem Ollama)."""

from __future__ import annotations

import pytest

from futebol_dataset.application.curar_dataset import CurarDataset
from futebol_dataset.domain.entidades import ExemploDeAvaliacao
from futebol_dataset.infrastructure.repositorio_jsonl import RepositorioJsonl

EXEMPLOS = [
    ExemploDeAvaliacao(
        pergunta="Quem é a maior artilheira das Copas do Mundo?",
        resposta_esperada="Marta, do Brasil, com 17 gols.",
        contexto="Marta tem 17 gols em Copas do Mundo.",
        palavras_chave=["Marta", "17"],
        fonte="corpus",
    ),
    ExemploDeAvaliacao(
        pergunta="Quem foi campeã em 2023?",
        resposta_esperada="A Espanha.",
        contexto="A Espanha venceu a Copa de 2023.",
        palavras_chave=["Espanha"],
        fonte="corpus",
    ),
]


def test_salva_e_recarrega_preservando_exemplos(tmp_path):
    caminho = tmp_path / "avaliacao.jsonl"
    repositorio = RepositorioJsonl(caminho)

    carregados = CurarDataset(repositorio).executar(EXEMPLOS)

    assert len(carregados) == 2
    assert carregados[0].pergunta == EXEMPLOS[0].pergunta
    assert carregados[0].palavras_chave == ["Marta", "17"]


def test_jsonl_tem_uma_linha_por_exemplo(tmp_path):
    caminho = tmp_path / "avaliacao.jsonl"
    RepositorioJsonl(caminho).salvar(EXEMPLOS)

    linhas = [l for l in caminho.read_text(encoding="utf-8").splitlines() if l.strip()]
    assert len(linhas) == 2


def test_dataset_vazio_e_rejeitado(tmp_path):
    repositorio = RepositorioJsonl(tmp_path / "avaliacao.jsonl")
    with pytest.raises(ValueError):
        CurarDataset(repositorio).executar([])


def test_linha_malformada_aponta_o_numero(tmp_path):
    caminho = tmp_path / "avaliacao.jsonl"
    caminho.write_text('{"pergunta": "sem os outros campos"}\n', encoding="utf-8")

    with pytest.raises(ValueError, match="Linha 1"):
        RepositorioJsonl(caminho).carregar()
