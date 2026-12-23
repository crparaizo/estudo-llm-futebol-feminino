"""Caso de uso: orquestrar o laço de tool-calling.

Repete o ciclo "pedir passo ao modelo -> executar tools pedidas -> devolver
resultados" até o modelo produzir uma resposta final (sem pedir mais tools).
Depende só das ports do domínio, então roda com um modelo fake nos testes.
"""

from __future__ import annotations

from collections.abc import Iterable

from futebol_tools.domain.ports import (
    Ferramenta,
    ModeloComFerramentas,
    ResultadoDeFerramenta,
)


class OrquestradorToolCalling:
    """Executa o laço de tool-calling até a resposta final."""

    def __init__(
        self,
        modelo: ModeloComFerramentas,
        ferramentas: Iterable[Ferramenta],
        max_iteracoes: int = 5,
    ):
        self._modelo = modelo
        self._ferramentas = {f.nome: f for f in ferramentas}
        self._max_iteracoes = max_iteracoes

    def executar(self, pergunta: str) -> str:
        resultados: tuple[ResultadoDeFerramenta, ...] = ()

        for _ in range(self._max_iteracoes):
            passo = self._modelo.proximo_passo(pergunta, resultados)

            if not passo.pediu_ferramenta:
                return passo.texto

            novos: list[ResultadoDeFerramenta] = []
            for chamada in passo.chamadas:
                ferramenta = self._ferramentas[chamada.nome]
                conteudo = ferramenta.executar(chamada.argumentos)
                novos.append(ResultadoDeFerramenta(chamada.id, conteudo))
            resultados = resultados + tuple(novos)

        raise RuntimeError("Laço de tool-calling excedeu o número máximo de iterações.")
