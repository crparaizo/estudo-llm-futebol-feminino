"""Ports (interfaces) do domínio.

A port de aplicação `AssistenteFutebol` declara a capacidade de responder uma
pergunta com um contexto. Quem implementa é o adapter em infrastructure/, que
encapsula a chain LCEL do LangChain. O domínio NUNCA importa langchain.
"""

from __future__ import annotations

from typing import Protocol


class AssistenteFutebol(Protocol):
    """Responde uma pergunta factual, dado um contexto textual."""

    def responder(self, contexto: str, pergunta: str) -> str:
        ...
