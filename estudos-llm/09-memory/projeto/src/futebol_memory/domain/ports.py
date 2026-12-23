"""Ports do domínio para memória de conversa.

- `MemoriaDeConversa`: guarda e devolve o histórico por thread. A janela
  deslizante é responsabilidade do adapter.
- `ModeloDeChat`: o LLM que recebe um histórico e devolve a próxima fala.

O domínio NUNCA importa langchain/langgraph/ollama.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

from futebol_memory.domain.entidades import Mensagem


class MemoriaDeConversa(Protocol):
    """Armazena o histórico de cada conversa, identificada por `thread`."""

    def historico(self, thread: str) -> list[Mensagem]:
        """Devolve as mensagens visíveis da thread (já com a janela aplicada)."""
        ...

    def acrescentar(self, thread: str, mensagem: Mensagem) -> None:
        """Anexa uma mensagem ao histórico da thread."""
        ...


class ModeloDeChat(Protocol):
    """LLM que, dado um histórico, gera a próxima resposta do assistente."""

    def responder(self, historico: Sequence[Mensagem]) -> str:
        ...
