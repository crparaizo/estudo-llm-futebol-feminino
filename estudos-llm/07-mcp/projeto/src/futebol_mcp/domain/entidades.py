"""Entidades do domínio de futebol feminino (puras, sem MCP)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Jogadora:
    """Uma jogadora de futebol feminino, com a fonte citada."""

    nome: str
    resumo: str
    fonte: str
