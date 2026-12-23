"""Entidades do domínio da avaliação (puras, sem LLM)."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class ExemploAvaliado:
    """A pergunta, o gabarito, as palavras-chave e a resposta do modelo."""

    pergunta: str
    resposta_esperada: str
    resposta_modelo: str
    palavras_chave: tuple[str, ...] = ()


@dataclass(frozen=True)
class ResultadoMetrica:
    """A pontuação de uma métrica para um exemplo (0.0 a 1.0)."""

    nome: str
    valor: float


@dataclass(frozen=True)
class RelatorioAvaliacao:
    """Agrega os resultados por exemplo e as médias por métrica."""

    por_exemplo: list[tuple[str, list[ResultadoMetrica]]] = field(default_factory=list)
    medias: dict[str, float] = field(default_factory=dict)
