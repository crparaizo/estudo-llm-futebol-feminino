"""Testes do laço de tool-calling com modelo FAKE (sem Ollama).

O modelo fake simula o ciclo real: na primeira rodada pede a tool; depois de
receber o resultado, devolve a resposta final.
"""

from __future__ import annotations

from futebol_tools.application.orquestrador_tool_calling import OrquestradorToolCalling
from futebol_tools.domain.ports import (
    ChamadaDeFerramenta,
    PassoDoModelo,
    ResultadoDeFerramenta,
)
from futebol_tools.infrastructure.ferramentas_corpus import ConsultaTitulos


class ModeloFake:
    """Pede a tool na 1ª rodada; responde usando o resultado na 2ª."""

    def proximo_passo(
        self,
        pergunta: str,
        resultados: tuple[ResultadoDeFerramenta, ...],
    ) -> PassoDoModelo:
        if not resultados:
            return PassoDoModelo(
                chamadas=(
                    ChamadaDeFerramenta(
                        id="c1", nome="titulos_da_selecao", argumentos={"nome": "Espanha"}
                    ),
                )
            )
        return PassoDoModelo(texto=f"Resposta final: {resultados[0].conteudo}")


def test_executa_tool_e_produz_resposta_final():
    orquestrador = OrquestradorToolCalling(
        modelo=ModeloFake(), ferramentas=[ConsultaTitulos()]
    )

    resultado = orquestrador.executar("Quantos títulos a Espanha tem?")

    assert "1 título da Copa do Mundo (2023)" in resultado


def test_sem_tool_devolve_texto_direto():
    class ModeloSemTool:
        def proximo_passo(self, pergunta, resultados):
            return PassoDoModelo(texto="resposta direta")

    orquestrador = OrquestradorToolCalling(
        modelo=ModeloSemTool(), ferramentas=[ConsultaTitulos()]
    )

    assert orquestrador.executar("oi") == "resposta direta"
