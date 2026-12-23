# Projeto — Tema 07 (MCP)

O servidor MCP (`MCPServer` do SDK `mcp` 2.x) fica na **borda** (`infrastructure/`), traduzindo tools/resources
do protocolo em chamadas ao domínio de futebol. O domínio não conhece o SDK `mcp`.

## Estrutura

```
src/futebol_mcp/
├── domain/          # entidade Jogadora + port RepositorioDeJogadoras (não importa mcp)
├── application/     # casos de uso BuscarJogadora, PanoramaSelecoes
├── infrastructure/  # servidor FastMCP (tools/resources) + repositório com os dados do corpus
└── interfaces/      # servidor_cli (stdio) e cliente_cli (sobe o servidor e chama a tool)
tests/               # repositório fake (sem subir o servidor MCP)
```

- **tool** `buscar_jogadora(nome)` — ação executável.
- **resource** `corpus://selecoes` — conteúdo legível por URI.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_mcp.interfaces.cliente_cli   # sobe servidor + cliente via stdio
```
