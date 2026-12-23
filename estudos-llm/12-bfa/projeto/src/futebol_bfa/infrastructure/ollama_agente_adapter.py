"""Adapter de `Agente` usando ChatOllama.

Único módulo que importa LangChain/Ollama. A pergunta chega já com o contexto do
corpus embutido pelo caso de uso.
"""

from __future__ import annotations

from langchain_ollama import ChatOllama

from futebol_bfa.infrastructure.config import ParametrosLLM


class OllamaAgenteAdapter:
    """Implementa `Agente` com ChatOllama."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        self._llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            seed=self._params.seed,
        )

    def responder(self, pergunta: str) -> str:
        prompt = f"Responda em uma frase: {pergunta}"
        return self._llm.invoke(prompt).content or ""
