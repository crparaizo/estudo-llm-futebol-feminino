"""Adapters de LLM para o agente usando ChatOllama.

Único módulo que importa LangChain/Ollama. Implementa:
- `ModeloDeAgente` com bind_tools (decide o passo do ReAct);
- `ModeloCritico` (passo de reflexão).
"""

from __future__ import annotations

from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage,
    ToolMessage,
)
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

from futebol_agente.domain.ferramentas_corpus import GolsEmCopas, TitulosCopa
from futebol_agente.domain.ports import (
    ChamadaDeFerramenta,
    Observacao,
    PassoDoAgente,
)
from futebol_agente.infrastructure.config import ParametrosLLM

_titulos = TitulosCopa()
_gols = GolsEmCopas()


@tool
def titulos_copa(selecao: str) -> str:
    """Nº de títulos de Copa do Mundo feminina de uma seleção, pelo nome."""
    return _titulos.executar({"selecao": selecao})


@tool
def gols_em_copas(jogadora: str) -> str:
    """Gols de uma jogadora na história das Copas do Mundo, pelo nome."""
    return _gols.executar({"jogadora": jogadora})


class OllamaModeloDeAgente:
    """Implementa `ModeloDeAgente` com ChatOllama + bind_tools."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        self._tools = [titulos_copa, gols_em_copas]
        self._nomes = [t.name for t in self._tools]
        llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            seed=self._params.seed,
        )
        self._llm = llm.bind_tools(self._tools)

    def proximo_passo(
        self, pergunta: str, observacoes: tuple[Observacao, ...]
    ) -> PassoDoAgente:
        mensagens: list = [
            SystemMessage(
                "Responda sobre futebol feminino usando SOMENTE as tools. "
                "Depois de obter os dados, responda em uma frase."
            ),
            HumanMessage(pergunta),
        ]
        # Reinsere no histórico as ações já executadas e suas observações.
        for i, obs in enumerate(observacoes):
            nome = self._nomes[i % len(self._nomes)]
            mensagens.append(
                AIMessage(
                    content="",
                    tool_calls=[{"id": obs.chamada_id, "name": nome, "args": {}}],
                )
            )
            mensagens.append(
                ToolMessage(content=obs.conteudo, tool_call_id=obs.chamada_id)
            )

        resposta = self._llm.invoke(mensagens)
        chamadas = tuple(
            ChamadaDeFerramenta(id=c["id"], nome=c["name"], argumentos=c["args"])
            for c in resposta.tool_calls
        )
        return PassoDoAgente(texto=resposta.content or "", chamadas=chamadas)


class OllamaModeloCritico:
    """Implementa `ModeloCritico` (Reflection) com ChatOllama."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        self._llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            seed=self._params.seed,
        )

    def revisar(self, pergunta: str, rascunho: str) -> str:
        prompt = (
            f"Pergunta: {pergunta}\n"
            f"Resposta rascunho: {rascunho}\n\n"
            "Critique a resposta (completa? correta? clara?) e, na última linha, escreva "
            "'Resposta final:' seguida da versão revisada em uma frase."
        )
        return self._llm.invoke(prompt).content or ""
