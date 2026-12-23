"""Adapter da port `ExtratorDeFicha` usando `with_structured_output`.

Único módulo que importa LangChain. Amarra o schema pydantic `FichaJogadora`
à saída do `ChatOllama`.
"""

from __future__ import annotations

from langchain_ollama import ChatOllama

from futebol_extracao.domain.modelos import FichaJogadora
from futebol_extracao.infrastructure.config import ParametrosLLM


class OllamaExtratorAdapter:
    """Implementa `ExtratorDeFicha` com saída estruturada."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()
        llm = ChatOllama(
            model=self._params.modelo,
            temperature=self._params.temperature,
            num_ctx=self._params.num_ctx,
            seed=self._params.seed,
        )
        self._runnable = llm.with_structured_output(FichaJogadora)

    def extrair(self, texto: str) -> FichaJogadora:
        return self._runnable.invoke(
            f"Extraia a ficha da jogadora do texto a seguir:\n{texto}"
        )
