"""Adapter da port `AssistenteFutebol` usando a chain LCEL do LangChain.

Único módulo do projeto que importa LangChain/langchain-ollama. A chain
`prompt | llm | parser` fica encapsulada aqui.
"""

from __future__ import annotations

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from futebol_langchain.infrastructure.config import ParametrosLLM


class LangChainOllamaAdapter:
    """Implementa `AssistenteFutebol` com a LCEL `prompt | llm | parser`."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "Você responde em português do Brasil, de forma curta e factual, "
                    "usando SOMENTE o contexto. Se não souber, diga que não sabe.",
                ),
                ("human", "Contexto:\n{contexto}\n\nPergunta: {pergunta}"),
            ]
        )
        llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            top_p=self._params.top_p,
            num_ctx=self._params.num_ctx,
            num_predict=self._params.num_predict,
            seed=self._params.seed,
        )
        self._chain = prompt | llm | StrOutputParser()

    def responder(self, contexto: str, pergunta: str) -> str:
        return self._chain.invoke({"contexto": contexto, "pergunta": pergunta})
