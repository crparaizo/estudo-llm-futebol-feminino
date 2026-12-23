"""Entidades do domínio de futebol feminino (puras, sem LLM)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class FatoHistorico:
    """Um fato factual, com a fonte citada."""

    texto: str
    fonte: str
