"""Ports (interfaces) do domínio do RAG.

Duas capacidades, cada uma com um adapter próprio em infrastructure/:

- `Retriever` (padrão do tema 05): recupera trechos relevantes da KB;
- `GeradorDeResposta` (padrão do tema 02): gera texto a partir de contexto + pergunta.

O domínio NUNCA importa chromadb/langchain/ollama.
"""

from __future__ import annotations

from typing import Protocol

from futebol_rag.domain.entidades import TrechoRecuperado


class Retriever(Protocol):
    """Recupera os trechos mais parecidos com a pergunta (retrieval do tema 05)."""

    def recuperar(self, pergunta: str, k: int = 2) -> list[TrechoRecuperado]:
        ...


class GeradorDeResposta(Protocol):
    """Gera uma resposta factual a partir de um contexto (geração do tema 02)."""

    def gerar(self, contexto: str, pergunta: str) -> str:
        ...
