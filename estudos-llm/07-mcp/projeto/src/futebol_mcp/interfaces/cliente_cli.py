"""Cliente MCP: sobe o servidor via stdio, lista e chama uma tool."""

from __future__ import annotations

import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters, stdio_client

# Diretório `src` deste projeto, para o subprocesso-servidor achar o pacote futebol_mcp.
_DIR_SRC = str(Path(__file__).resolve().parents[2])


async def rodar() -> None:
    # Garante que o subprocesso-servidor tenha o pacote no PYTHONPATH, independentemente
    # de como o cliente foi iniciado.
    env = dict(os.environ)
    env["PYTHONPATH"] = _DIR_SRC + os.pathsep + env.get("PYTHONPATH", "")

    # Inicia o servidor (interfaces.servidor_cli) como subprocesso stdio.
    parametros = StdioServerParameters(
        command=sys.executable,
        args=["-m", "futebol_mcp.interfaces.servidor_cli"],
        env=env,
    )

    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()

            tools = await sessao.list_tools()
            print("Tools disponíveis:", [t.name for t in tools.tools])

            resultado = await sessao.call_tool("buscar_jogadora", {"nome": "Marta"})
            print("buscar_jogadora('Marta') ->", resultado.content[0].text)

            recurso = await sessao.read_resource("corpus://selecoes")
            print("corpus://selecoes ->\n" + recurso.contents[0].text)


def main() -> None:
    asyncio.run(rodar())


if __name__ == "__main__":
    main()
