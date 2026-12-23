"""Adapter da port `GeradorDeResposta` usando a chain LCEL do LangChain (padrão do tema 02).

Único lugar que importa langchain-ollama para a etapa de geração.
"""

from __future__ import annotations

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

from futebol_rag.infrastructure.config import ParametrosRAG


class OllamaGerador:
    """Implementa `GeradorDeResposta` com a LCEL `prompt | llm | parser`."""

    def __init__(self, params: ParametrosRAG | None = None):
        self._params = params or ParametrosRAG()

        prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "Você responde em português do Brasil, de forma curta e factual, "
                    "usando SOMENTE o contexto. Se não estiver no contexto, diga que não sabe.",
                ),
                ("human", "Contexto:\n{contexto}\n\nPergunta: {pergunta}"),
            ]
        )
        llm = ChatOllama(
            model=self._params.modelo_chat,
            temperature=self._params.temperature,
            top_p=self._params.top_p,
            num_ctx=self._params.num_ctx,
            num_predict=self._params.num_predict,
            seed=self._params.seed,
        )
        self._chain = prompt | llm | StrOutputParser()

    def gerar(self, contexto: str, pergunta: str) -> str:
        return self._chain.invoke({"contexto": contexto, "pergunta": pergunta})
