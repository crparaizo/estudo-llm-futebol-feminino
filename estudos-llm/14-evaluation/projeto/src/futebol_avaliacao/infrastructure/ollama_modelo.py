"""Adapter da port `ModeloAvaliado` usando ChatOllama (padrão do tema 02).

Único módulo que importa langchain-ollama. É o modelo SOB AVALIAÇÃO (qwen3:0.6b).
"""

from __future__ import annotations

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from futebol_avaliacao.infrastructure.config import ParametrosModelo


class OllamaModelo:
    """Implementa `ModeloAvaliado` chamando o ChatOllama configurado."""

    def __init__(self, params: ParametrosModelo | None = None):
        self._params = params or ParametrosModelo()
        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", "Responda em português do Brasil, de forma curta e factual."),
                ("human", "{pergunta}"),
            ]
        )
        llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            num_ctx=self._params.num_ctx,
            num_predict=self._params.num_predict,
            seed=self._params.seed,
        )
        self._chain = prompt | llm | StrOutputParser()

    def responder(self, pergunta: str) -> str:
        return self._chain.invoke({"pergunta": pergunta})
