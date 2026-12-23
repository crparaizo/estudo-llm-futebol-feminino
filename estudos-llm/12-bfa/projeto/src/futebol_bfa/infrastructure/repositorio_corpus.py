"""Adapter de `RepositorioDeSelecoes` com os dados do corpus.

Fonte dos dados: shared/corpus/futebol_feminino.md
(FIFA Women's World Cup — Wikipedia).
"""

from __future__ import annotations

_SELECOES = {
    "estados unidos": "4 títulos de Copa do Mundo (1991, 1999, 2015, 2019).",
    "alemanha": "2 títulos de Copa do Mundo (2003, 2007).",
    "japão": "1 título de Copa do Mundo (2011).",
    "noruega": "1 título de Copa do Mundo (1995).",
    "espanha": "1 título de Copa do Mundo (2023).",
    "brasil": "Nenhum título mundial; vice em 2007. Recordista da Copa América (9 títulos).",
}


class RepositorioCorpus:
    """Implementa `RepositorioDeSelecoes` sobre um dicionário em memória."""

    def listar_nomes(self) -> list[str]:
        return sorted(_SELECOES)

    def contexto(self, nome: str) -> str | None:
        return _SELECOES.get(nome.strip().lower())
