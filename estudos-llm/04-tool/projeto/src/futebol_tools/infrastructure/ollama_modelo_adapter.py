"""Adapter de `ModeloComFerramentas` usando ChatOllama + bind_tools.

Único módulo que importa LangChain. Traduz o protocolo do domínio
(`PassoDoModelo`, `ChamadaDeFerramenta`) para as mensagens do LangChain e de
volta. A cada chamada, reconstrói o histórico a partir dos resultados recebidos.
"""

from __future__ import annotations

from langchain_core.messages import AIMessage, HumanMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from futebol_tools.domain.ports import (
    ChamadaDeFerramenta,
    PassoDoModelo,
    ResultadoDeFerramenta,
)
from futebol_tools.infrastructure.config import ParametrosLLM
from futebol_tools.infrastructure.ferramentas_corpus import ConsultaTitulos

_consulta = ConsultaTitulos()


@tool
def titulos_da_selecao(nome: str) -> str:
    """Retorna os títulos de Copa do Mundo de uma seleção de futebol feminino pelo nome."""
    return _consulta.executar({"nome": nome})


class OllamaModeloAdapter:
    """Implementa `ModeloComFerramentas` com ChatOllama e tool-calling."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        self._tools = [titulos_da_selecao]
        llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            seed=self._params.seed,
        )
        self._llm = llm.bind_tools(self._tools)

    def proximo_passo(
        self,
        pergunta: str,
        resultados: tuple[ResultadoDeFerramenta, ...],
    ) -> PassoDoModelo:
        mensagens: list = [HumanMessage(pergunta)]

        # Reinsere no histórico as tools já executadas (pedido do modelo + resultado).
        for r in resultados:
            mensagens.append(
                AIMessage(
                    content="",
                    tool_calls=[
                        {"id": r.chamada_id, "name": titulos_da_selecao.name, "args": {}}
                    ],
                )
            )
            mensagens.append(ToolMessage(content=r.conteudo, tool_call_id=r.chamada_id))

        resposta = self._llm.invoke(mensagens)
        chamadas = tuple(
            ChamadaDeFerramenta(id=c["id"], nome=c["name"], argumentos=c["args"])
            for c in resposta.tool_calls
        )
        return PassoDoModelo(texto=resposta.content or "", chamadas=chamadas)
