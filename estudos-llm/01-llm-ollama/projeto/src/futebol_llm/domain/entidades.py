"""Entidades do domínio de futebol feminino.

O domínio é o centro da aplicação: não conhece Ollama, LangChain nem HTTP.
São apenas dados e regras de negócio puras.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Jogadora:
    """Uma jogadora de seleção."""

    nome: str
    selecao: str
    gols_copa: int = 0


@dataclass(frozen=True)
class FatoHistorico:
    """Um fato factual sobre futebol feminino, com a fonte citada."""

    texto: str
    fonte: str


@dataclass(frozen=True)
class Selecao:
    """Uma seleção nacional de futebol feminino."""

    nome: str
    titulos_copa_do_mundo: int = 0
    jogadoras: tuple[Jogadora, ...] = field(default_factory=tuple)
