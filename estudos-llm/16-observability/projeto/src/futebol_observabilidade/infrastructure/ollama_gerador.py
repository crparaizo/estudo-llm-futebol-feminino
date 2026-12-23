"""Adapter da port `GeradorDeResposta` usando ChatOllama (padrão do tema 02).

Único módulo que importa langchain-ollama.
"""

from __future__ import annotations

from langchain_ollama import ChatOllama

from futebol_observabilidade.infrastructure.config import ParametrosLLM


class OllamaGerador:
    """Implementa `GeradorDeResposta` chamando o ChatOllama configurado."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        self._llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            num_ctx=self._params.num_ctx,
            num_predict=self._params.num_predict,
            seed=self._params.seed,
        )

    def gerar(self, pergunta: str) -> str:
        return self._llm.invoke(pergunta).content
