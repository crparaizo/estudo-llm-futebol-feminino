"""Testes das métricas determinísticas e do Avaliador (sem Ollama)."""

from __future__ import annotations

from futebol_avaliacao.application.avaliador import Avaliador
from futebol_avaliacao.domain.entidades import ExemploAvaliado
from futebol_avaliacao.domain.metricas import (
    CoberturaDeChaves,
    ExactMatch,
    SubstringMatch,
)


def _exemplo(resposta: str) -> ExemploAvaliado:
    return ExemploAvaliado(
        pergunta="Quem é a maior artilheira das Copas?",
        resposta_esperada="Marta, do Brasil, com 17 gols.",
        resposta_modelo=resposta,
        palavras_chave=("Marta", "17"),
    )


def test_exact_match_ignora_acento_e_caixa():
    assert ExactMatch().pontuar(_exemplo("MARTA, DO BRASIL, COM 17 GOLS.")) == 1.0
    assert ExactMatch().pontuar(_exemplo("Foi a Marta.")) == 0.0


def test_substring_match():
    metrica = SubstringMatch()
    assert metrica.pontuar(_exemplo("A resposta: Marta, do Brasil, com 17 gols.")) == 1.0
    assert metrica.pontuar(_exemplo("Não sei dizer.")) == 0.0


def test_cobertura_de_chaves_parcial_e_total():
    metrica = CoberturaDeChaves()
    assert metrica.pontuar(_exemplo("Marta marcou muitos gols")) == 0.5
    assert metrica.pontuar(_exemplo("Marta com 17 gols")) == 1.0


class ModeloFake:
    """Satisfaz a port `ModeloAvaliado` devolvendo uma resposta fixa."""

    def __init__(self, resposta: str) -> None:
        self._resposta = resposta

    def responder(self, pergunta: str) -> str:
        return self._resposta


def test_avaliador_agrega_medias():
    dataset = [
        {
            "pergunta": "Quem é a maior artilheira das Copas?",
            "resposta_esperada": "Marta, do Brasil, com 17 gols.",
            "palavras_chave": ["Marta", "17"],
        }
    ]
    modelo = ModeloFake("Marta, do Brasil, com 17 gols.")
    metricas = [ExactMatch(), SubstringMatch(), CoberturaDeChaves()]

    relatorio = Avaliador(modelo, metricas).avaliar(dataset)

    assert relatorio.medias["exact_match"] == 1.0
    assert relatorio.medias["substring_match"] == 1.0
    assert relatorio.medias["cobertura_chaves"] == 1.0
    assert len(relatorio.por_exemplo) == 1
