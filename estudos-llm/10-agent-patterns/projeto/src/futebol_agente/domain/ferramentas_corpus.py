"""Tools do domínio: consultas ao corpus de futebol feminino.

São puras (sem LLM): recebem argumentos e devolvem texto.
Fonte dos dados: shared/corpus/futebol_feminino.md
(FIFA Women's World Cup / Marta (footballer) — Wikipedia).
"""

from __future__ import annotations

_TITULOS = {
    "estados unidos": "4 (1991, 1999, 2015, 2019)",
    "alemanha": "2 (2003, 2007)",
    "japão": "1 (2011)",
    "noruega": "1 (1995)",
    "espanha": "1 (2023)",
    "brasil": "0 (melhor campanha: vice em 2007)",
}

_ARTILHEIRAS = {
    "marta": "17 gols (Brasil) — recorde da Copa do Mundo",
    "birgit prinz": "14 gols (Alemanha)",
    "abby wambach": "14 gols (EUA)",
    "cristiane": "11 gols (Brasil)",
}


class TitulosCopa:
    """Tool: títulos de Copa do Mundo de uma seleção."""

    nome = "titulos_copa"

    def executar(self, argumentos: dict) -> str:
        selecao = str(argumentos.get("selecao", "")).strip().lower()
        return _TITULOS.get(selecao, f"sem dados sobre '{selecao}'")


class GolsEmCopas:
    """Tool: gols de uma jogadora na história das Copas."""

    nome = "gols_em_copas"

    def executar(self, argumentos: dict) -> str:
        jogadora = str(argumentos.get("jogadora", "")).strip().lower()
        return _ARTILHEIRAS.get(jogadora, f"sem dados sobre '{jogadora}'")
