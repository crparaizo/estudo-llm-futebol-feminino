"""Ports do domínio para skills.

- `Skill`: capacidade plugável com nome, descrição e execução. O schema de entrada
  é validado dentro de cada skill concreta (com Pydantic, em application/).
- `ModeloDeTexto`: o LLM que gera texto a partir de um prompt.

O domínio NUNCA importa langchain/ollama.
"""

from __future__ import annotations

from typing import Protocol


class Skill(Protocol):
    """Uma capacidade plugável, identificada por nome."""

    @property
    def nome(self) -> str:
        ...

    @property
    def descricao(self) -> str:
        ...

    def executar(self, argumentos: dict) -> str:
        ...


class ModeloDeTexto(Protocol):
    """LLM que, dado um prompt, devolve um texto."""

    def responder(self, prompt: str) -> str:
        ...
