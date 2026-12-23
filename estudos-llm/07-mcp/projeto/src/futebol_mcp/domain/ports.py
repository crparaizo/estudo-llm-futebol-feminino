"""Ports (interfaces) do domínio.

A port `RepositorioDeJogadoras` declara as consultas ao domínio de futebol. O servidor
MCP (em infrastructure/) traduz as tools/resources do protocolo em chamadas a esta port.
O domínio NUNCA importa o SDK `mcp`.
"""

from __future__ import annotations

from typing import Protocol

from futebol_mcp.domain.entidades import Jogadora


class RepositorioDeJogadoras(Protocol):
    """Consulta jogadoras e o panorama das seleções."""

    def buscar(self, nome: str) -> Jogadora | None:
        """Retorna a jogadora pelo nome, ou None se não houver dados."""
        ...

    def panorama_selecoes(self) -> str:
        """Retorna o panorama textual das principais seleções."""
        ...
