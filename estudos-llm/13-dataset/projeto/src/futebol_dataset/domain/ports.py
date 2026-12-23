"""Ports (interfaces) do domínio do dataset.

`RepositorioDeDataset` abstrai onde/como os exemplos são persistidos. O adapter
concreto (JSONL em disco) vive em infrastructure/; o domínio não conhece o formato.
"""

from __future__ import annotations

from typing import Protocol

from futebol_dataset.domain.entidades import ExemploDeAvaliacao


class RepositorioDeDataset(Protocol):
    """Persiste e recupera exemplos de avaliação."""

    def salvar(self, exemplos: list[ExemploDeAvaliacao]) -> None:
        ...

    def carregar(self) -> list[ExemploDeAvaliacao]:
        ...
