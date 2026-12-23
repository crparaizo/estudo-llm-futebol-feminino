"""Adapter da port `RepositorioDeJogadoras` com dados do corpus (em memória).

Sem dependência externa: serve os fatos do corpus de futebol feminino. É o que o
servidor MCP consulta.
"""

from __future__ import annotations

from futebol_mcp.domain.entidades import Jogadora

# Dados do corpus (shared/corpus/futebol_feminino.md).
_JOGADORAS: dict[str, Jogadora] = {
    "marta": Jogadora(
        nome="Marta",
        resumo="Marta (Brasil): maior artilheira da história das Copas do Mundo, com 17 gols.",
        fonte="Marta (footballer) — Wikipedia",
    ),
    "homare sawa": Jogadora(
        nome="Homare Sawa",
        resumo="Homare Sawa (Japão): eleita melhor do mundo pela FIFA em 2011.",
        fonte="Homare Sawa — Wikipedia",
    ),
    "aitana bonmatí": Jogadora(
        nome="Aitana Bonmatí",
        resumo="Aitana Bonmatí (Espanha): Bola de Ouro Feminina em 2023, 2024 e 2025.",
        fonte="UEFA — notícias oficiais",
    ),
}

_PANORAMA_SELECOES = (
    "Brasil: sede da Copa do Mundo de 2027; nove títulos da Copa América Feminina.\n"
    "Estados Unidos: tetracampeão mundial (1991, 1999, 2015, 2019).\n"
    "Alemanha: bicampeã mundial (2003, 2007).\n"
    "(fonte: FIFA Women's World Cup — Wikipedia)"
)


class RepositorioCorpus:
    """Implementa `RepositorioDeJogadoras` com os fatos do corpus."""

    def buscar(self, nome: str) -> Jogadora | None:
        return _JOGADORAS.get(nome.strip().lower())

    def panorama_selecoes(self) -> str:
        return _PANORAMA_SELECOES
