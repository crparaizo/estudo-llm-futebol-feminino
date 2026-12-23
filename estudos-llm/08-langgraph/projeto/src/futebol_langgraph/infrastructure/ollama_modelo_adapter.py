"""Adapter de `ModeloDeTexto` usando ChatOllama.

Único módulo deste projeto que importa LangChain/Ollama. Isola o provider atrás
da port do domínio.
"""

from __future__ import annotations

from langchain_ollama import ChatOllama

from futebol_langgraph.infrastructure.config import ParametrosLLM


class OllamaModeloAdapter:
    """Implementa `ModeloDeTexto` com ChatOllama."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        self._llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            seed=self._params.seed,
        )

    def responder(self, prompt: str) -> str:
        return self._llm.invoke(prompt).content or ""
