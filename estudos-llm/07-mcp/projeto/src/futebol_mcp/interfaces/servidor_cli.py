"""Ponto de entrada do servidor MCP via transporte stdio."""

from __future__ import annotations

from futebol_mcp.infrastructure.servidor_mcp import construir_servidor


def main() -> None:
    construir_servidor().run(transport="stdio")


if __name__ == "__main__":
    main()
