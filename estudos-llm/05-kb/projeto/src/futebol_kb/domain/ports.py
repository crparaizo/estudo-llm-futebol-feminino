"""Ports (interfaces) do domínio da KB.

A port `RepositorioDeConhecimento` declara as duas capacidades da KB: indexar
documentos e buscar os trechos mais parecidos com uma consulta. Quem implementa é o
adapter em infrastructure/, que fala com o chromadb + embeddings do Ollama. O domínio
NUNCA importa chromadb/langchain/ollama.
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Protocol

from futebol_kb.domain.entidades import Documento, TrechoRecuperado


class RepositorioDeConhecimento(Protocol):
    """Base de conhecimento pesquisável por similaridade."""

    def indexar(self, documentos: Iterable[Documento]) -> None:
        """Gera embeddings dos documentos e os persiste no vector store."""
        ...

    def buscar(self, consulta: str, k: int = 2) -> list[TrechoRecuperado]:
        """Retorna os `k` trechos mais parecidos com a consulta."""
        ...
