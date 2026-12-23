"""Adapters de `Ferramenta`: tools que consultam o corpus de futebol feminino.

Fonte dos dados: shared/corpus/futebol_feminino.md
(FIFA Women's World Cup — Wikipedia).
"""

from __future__ import annotations

_TITULOS_COPA = {
    "estados unidos": "4 títulos da Copa do Mundo (1991, 1999, 2015, 2019)",
    "alemanha": "2 títulos da Copa do Mundo (2003, 2007)",
    "japão": "1 título da Copa do Mundo (2011)",
    "noruega": "1 título da Copa do Mundo (1995)",
    "espanha": "1 título da Copa do Mundo (2023)",
    "brasil": "nenhum título da Copa do Mundo; melhor campanha: vice em 2007",
}


class ConsultaTitulos:
    """Tool: títulos de Copa do Mundo de uma seleção, pelo nome."""

    nome = "titulos_da_selecao"

    def executar(self, argumentos: dict) -> str:
        selecao = str(argumentos.get("nome", "")).strip().lower()
        return _TITULOS_COPA.get(selecao, f"Sem dados sobre a seleção '{selecao}'.")
