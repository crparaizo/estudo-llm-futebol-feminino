"""Caso de uso JulgarRespostas: o modelo avaliado responde e o juiz dá o veredito.

Garante na construção que o juiz é um modelo DISTINTO do avaliado (evita
auto-preferência). Não conhece Ollama: só as ports do domínio.
"""

from __future__ import annotations

from futebol_juiz.domain.modelos import CasoDeJulgamento, Veredito
from futebol_juiz.domain.ports import Juiz, ModeloAvaliado


class JulgarRespostas:
    """Para cada pergunta: avaliado responde, juiz emite um `Veredito`."""

    def __init__(self, avaliado: ModeloAvaliado, juiz: Juiz):
        self._avaliado = avaliado
        self._juiz = juiz

    def executar(self, exemplos: list[dict]) -> list[tuple[str, str, Veredito]]:
        resultados: list[tuple[str, str, Veredito]] = []
        for exemplo in exemplos:
            resposta = self._avaliado.responder(exemplo["pergunta"])
            caso = CasoDeJulgamento(
                pergunta=exemplo["pergunta"],
                resposta_esperada=exemplo["resposta_esperada"],
                resposta_modelo=resposta,
            )
            resultados.append((exemplo["pergunta"], resposta, self._juiz.julgar(caso)))
        return resultados
