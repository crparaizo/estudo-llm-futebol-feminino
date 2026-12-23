"""Resumo executável — Tema 07: MCP (Model Context Protocol).

O MCP padroniza como um cliente (ex.: um app de LLM) descobre e usa capacidades de um
servidor. Duas capacidades aparecem aqui:

- TOOLS: ações que o cliente pode EXECUTAR (ex.: `buscar_jogadora(nome)`);
- RESOURCES: conteúdo que o cliente pode LER por uma URI (ex.: `corpus://selecoes`).

Transporte: STDIO. O servidor roda como um subprocesso e cliente/servidor conversam
por stdin/stdout usando JSON-RPC. Este mesmo arquivo é as duas pontas:

    py resumo.py --server   # modo servidor (o cliente o inicia por baixo dos panos)
    py resumo.py            # modo cliente: sobe o servidor via stdio, lista e chama tools

Pré-requisitos: só o SDK `mcp` (não precisa de Ollama).
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

import asyncio
import sys

from mcp.server.mcpserver import MCPServer

# ----------------------------------------------------------------------------------
# SERVIDOR — expõe tools e resources sobre o corpus de futebol feminino.
# No SDK `mcp` 2.x o servidor de alto nível chama-se MCPServer (era FastMCP no 1.x).
# ----------------------------------------------------------------------------------
mcp = MCPServer("futebol-feminino")

# Dados do corpus (shared/corpus/futebol_feminino.md).
# Fonte: Marta/Homare Sawa/Aitana Bonmatí — Wikipedia.
_JOGADORAS = {
    "marta": "Marta (Brasil): maior artilheira da história das Copas do Mundo, com 17 gols.",
    "homare sawa": "Homare Sawa (Japão): melhor do mundo pela FIFA em 2011.",
    "aitana bonmatí": "Aitana Bonmatí (Espanha): Bola de Ouro em 2023, 2024 e 2025.",
}

# Resource (shared/corpus/futebol_feminino.md). Fonte: FIFA Women's World Cup — Wikipedia.
_SELECOES = (
    "Brasil: sede da Copa de 2027; nove títulos da Copa América Feminina.\n"
    "Estados Unidos: tetracampeão mundial (1991, 1999, 2015, 2019).\n"
    "Alemanha: bicampeã mundial (2003, 2007)."
)


@mcp.tool()
def buscar_jogadora(nome: str) -> str:
    """Busca o resumo factual de uma jogadora de futebol feminino pelo nome."""
    return _JOGADORAS.get(nome.strip().lower(), f"Sem dados sobre a jogadora '{nome}'.")


@mcp.resource("corpus://selecoes")
def corpus_selecoes() -> str:
    """Panorama das principais seleções de futebol feminino."""
    return _SELECOES


# ----------------------------------------------------------------------------------
# CLIENTE — sobe o servidor via stdio, lista e chama as tools.
# ----------------------------------------------------------------------------------
async def rodar_cliente() -> None:
    from mcp import ClientSession, StdioServerParameters, stdio_client

    # Inicia ESTE arquivo em modo servidor como subprocesso, falando por stdio.
    parametros = StdioServerParameters(command=sys.executable, args=[__file__, "--server"])

    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()

            # Descobre as tools disponíveis no servidor.
            tools = await sessao.list_tools()
            print("Tools disponíveis:", [t.name for t in tools.tools])

            # Chama uma tool.
            resultado = await sessao.call_tool("buscar_jogadora", {"nome": "Marta"})
            print("buscar_jogadora('Marta') ->", resultado.content[0].text)

            # Lê um resource.
            recurso = await sessao.read_resource("corpus://selecoes")
            print("corpus://selecoes ->\n" + recurso.contents[0].text)


def main() -> None:
    if "--server" in sys.argv:
        # Modo servidor: entrega o stdio ao FastMCP (bloqueante).
        mcp.run(transport="stdio")
    else:
        asyncio.run(rodar_cliente())


if __name__ == "__main__":
    main()
