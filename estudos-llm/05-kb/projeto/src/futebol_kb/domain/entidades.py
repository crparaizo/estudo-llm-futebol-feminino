"""Entidades do domínio de futebol feminino (puras, sem LLM/vector store)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Documento:
    """Um documento a indexar na KB, com a fonte citada."""

    texto: str
    fonte: str


@dataclass(frozen=True)
class TrechoRecuperado:
    """Um trecho retornado pela busca por similaridade."""

    texto: str
    fonte: str
