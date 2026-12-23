"""Entidades do domínio de conversa (puras, sem langchain)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Mensagem:
    """Uma mensagem da conversa. `papel` é 'humano' ou 'assistente'."""

    papel: str
    texto: str
