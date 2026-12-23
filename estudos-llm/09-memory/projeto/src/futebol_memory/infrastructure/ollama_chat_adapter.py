"""Adapter de `ModeloDeChat` usando ChatOllama.

Único módulo que importa LangChain/Ollama. Converte as `Mensagem` do domínio nas
mensagens do LangChain antes de chamar o modelo.
"""

from __future__ import annotations

from collections.abc import Sequence

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langchain_ollama import ChatOllama

from futebol_memory.domain.entidades import Mensagem
from futebol_memory.infrastructure.config import ParametrosLLM


class OllamaChatAdapter:
    """Implementa `ModeloDeChat` com ChatOllama."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        self._llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            seed=self._params.seed,
        )

    def responder(self, historico: Sequence[Mensagem]) -> str:
        mensagens: list[BaseMessage] = []
        for m in historico:
            if m.papel == "assistente":
                mensagens.append(AIMessage(m.texto))
            else:
                mensagens.append(HumanMessage(m.texto))
        return self._llm.invoke(mensagens).content or ""
