"""Fatos do corpus (shared/corpus/futebol_feminino.md) como entidades."""

from __future__ import annotations

from futebol_langchain.domain.entidades import FatoHistorico

FATOS_FUTEBOL_FEMININO: tuple[FatoHistorico, ...] = (
    FatoHistorico(
        texto=(
            "A seleção do Brasil tem nove títulos da Copa América Feminina (recorde do "
            "torneio) e será sede da Copa do Mundo Feminina de 2027."
        ),
        fonte="FIFA Women's World Cup — Wikipedia",
    ),
    FatoHistorico(
        texto="A Alemanha é bicampeã mundial (2003 e 2007).",
        fonte="Germany women's national football team — Wikipedia",
    ),
)
