"""Servidor MCP (MCPServer) — borda que expõe o domínio pelo protocolo.

No SDK `mcp` 2.x o servidor de alto nível chama-se MCPServer (era FastMCP no 1.x).
Único módulo que importa o SDK `mcp`. Traduz as tools/resources do MCP em chamadas aos
casos de uso. O domínio de futebol não sabe que o MCP existe.

Execução como servidor stdio: `python -m futebol_mcp.interfaces.servidor_cli`.
"""

from __future__ import annotations

from mcp.server.mcpserver import MCPServer

from futebol_mcp.application.consultas import BuscarJogadora, PanoramaSelecoes
from futebol_mcp.infrastructure.repositorio_corpus import RepositorioCorpus


def construir_servidor() -> MCPServer:
    """Monta o servidor MCP ligando tools/resources aos casos de uso do domínio."""
    mcp = MCPServer("futebol-feminino")
    repositorio = RepositorioCorpus()
    buscar_jogadora_uc = BuscarJogadora(repositorio)
    panorama_uc = PanoramaSelecoes(repositorio)

    @mcp.tool()
    def buscar_jogadora(nome: str) -> str:
        """Busca o resumo factual de uma jogadora de futebol feminino pelo nome."""
        return buscar_jogadora_uc.executar(nome)

    @mcp.resource("corpus://selecoes")
    def corpus_selecoes() -> str:
        """Panorama das principais seleções de futebol feminino."""
        return panorama_uc.executar()

    return mcp
