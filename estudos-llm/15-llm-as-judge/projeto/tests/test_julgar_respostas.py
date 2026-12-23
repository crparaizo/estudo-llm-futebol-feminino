"""Testes do caso de uso com juiz e avaliado FAKE (sem Ollama)."""

from __future__ import annotations

from futebol_juiz.application.julgar_respostas import JulgarRespostas
from futebol_juiz.domain.modelos import CasoDeJulgamento, Veredito


class AvaliadoFake:
    """Satisfaz `ModeloAvaliado` com resposta fixa."""

    def responder(self, pergunta: str) -> str:
        return "Marta, do Brasil, com 17 gols."


class JuizFake:
    """Satisfaz `Juiz` registrando o caso recebido e devolvendo nota fixa."""

    def __init__(self) -> None:
        self.ultimo_caso: CasoDeJulgamento | None = None

    def julgar(self, caso: CasoDeJulgamento) -> Veredito:
        self.ultimo_caso = caso
        return Veredito(nota=10, justificativa="Bate com o gabarito.")


EXEMPLOS = [
    {
        "pergunta": "Quem é a maior artilheira das Copas?",
        "resposta_esperada": "Marta, do Brasil, com 17 gols.",
    }
]


def test_juiz_recebe_resposta_do_avaliado():
    juiz = JuizFake()
    resultados = JulgarRespostas(AvaliadoFake(), juiz).executar(EXEMPLOS)

    assert juiz.ultimo_caso is not None
    assert juiz.ultimo_caso.resposta_modelo == "Marta, do Brasil, com 17 gols."
    assert resultados[0][2].nota == 10


def test_veredito_valida_faixa_de_nota():
    import pytest
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        Veredito(nota=11, justificativa="fora da faixa")
