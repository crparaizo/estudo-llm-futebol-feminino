"""Entidades do domínio (puras, sem LLM/vector store)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class TrechoRecuperado:
    """Um trecho recuperado da KB pelo retriever, com a fonte citada."""

    texto: str
    fonte: str


@dataclass(frozen=True)
class RespostaRAG:
    """A resposta final do RAG, com os trechos que a embasaram."""

    resposta: str
    trechos: tuple[TrechoRecuperado, ...]
