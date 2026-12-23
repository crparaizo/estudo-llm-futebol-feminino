"""Política do agente: laço ReAct + passo de Reflection.

Esta é a POLÍTICA (como o agente age), escrita só contra ports. Não sabe que o
LLM é Ollama nem que as tools leem o corpus, então roda com fakes nos testes.
"""

from __future__ import annotations

from collections.abc import Iterable

from futebol_agente.domain.ports import (
    Ferramenta,
    ModeloCritico,
    ModeloDeAgente,
    Observacao,
)


class AgenteReAct:
    """Executa o laço ReAct (raciocínio -> ação -> observação) até a resposta."""

    def __init__(
        self,
        modelo: ModeloDeAgente,
        ferramentas: Iterable[Ferramenta],
        max_iteracoes: int = 5,
    ):
        self._modelo = modelo
        self._ferramentas = {f.nome: f for f in ferramentas}
        self._max_iteracoes = max_iteracoes

    def responder(self, pergunta: str) -> str:
        observacoes: tuple[Observacao, ...] = ()

        for _ in range(self._max_iteracoes):
            passo = self._modelo.proximo_passo(pergunta, observacoes)

            if not passo.pediu_ferramenta:
                return passo.texto

            novas: list[Observacao] = []
            for chamada in passo.chamadas:
                conteudo = self._ferramentas[chamada.nome].executar(chamada.argumentos)
                novas.append(Observacao(chamada.id, conteudo))
            observacoes = observacoes + tuple(novas)

        raise RuntimeError("Laço ReAct excedeu o número máximo de iterações.")


class AgenteComReflexao:
    """Compõe ReAct + Reflection: gera um rascunho e depois o revisa."""

    def __init__(self, react: AgenteReAct, critico: ModeloCritico):
        self._react = react
        self._critico = critico

    def responder(self, pergunta: str) -> str:
        rascunho = self._react.responder(pergunta)
        return self._critico.revisar(pergunta, rascunho)
