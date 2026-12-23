"""Ports do domínio do BFA.

- `Agente`: o que sabe responder uma pergunta (chamando o LLM por dentro).
- `RepositorioDeSelecoes`: fonte dos dados das seleções (corpus).

O domínio NUNCA importa fastapi/langchain/ollama.
"""

from __future__ import annotations

from typing import Protocol


class Agente(Protocol):
    """Responde uma pergunta em linguagem natural sobre futebol feminino."""

    def responder(self, pergunta: str) -> str:
        ...


class RepositorioDeSelecoes(Protocol):
    """Fonte dos dados de seleções (nome -> resumo factual)."""

    def listar_nomes(self) -> list[str]:
        ...

    def contexto(self, nome: str) -> str | None:
        """Resumo factual de uma seleção pelo nome, ou None se desconhecida."""
        ...
