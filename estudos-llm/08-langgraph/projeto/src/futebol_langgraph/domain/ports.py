"""Ports do domínio para o fluxo de perguntas sobre seleções.

O domínio só conhece a INTERFACE do modelo de texto. A implementação concreta
(ChatOllama) vive em infrastructure/. O domínio NUNCA importa langgraph/langchain.
"""

from __future__ import annotations

from typing import Protocol


class ModeloDeTexto(Protocol):
    """LLM que, dado um prompt, devolve um texto."""

    def responder(self, prompt: str) -> str:
        ...
