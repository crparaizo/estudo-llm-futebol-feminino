"""Fonte de fatos do corpus, como entidades de domínio.

Trechos retirados de shared/corpus/futebol_feminino.md, com a fonte preservada.
"""

from __future__ import annotations

from futebol_llm.domain.entidades import FatoHistorico

FATOS_FUTEBOL_FEMININO: tuple[FatoHistorico, ...] = (
    FatoHistorico(
        texto=(
            "Marta é a maior artilheira da história das Copas do Mundo de futebol, "
            "com 17 gols (recorde entre homens e mulheres), e foi eleita a melhor "
            "jogadora do mundo pela FIFA seis vezes."
        ),
        fonte="Marta (footballer) — Wikipedia",
    ),
    FatoHistorico(
        texto=(
            "Os Estados Unidos são a seleção mais vitoriosa da Copa do Mundo Feminina, "
            "com 4 títulos (1991, 1999, 2015, 2019)."
        ),
        fonte="FIFA Women's World Cup — Wikipedia",
    ),
    FatoHistorico(
        texto="A Espanha foi campeã da Copa do Mundo Feminina de 2023, seu primeiro título mundial.",
        fonte="FIFA Women's World Cup — Wikipedia",
    ),
)
