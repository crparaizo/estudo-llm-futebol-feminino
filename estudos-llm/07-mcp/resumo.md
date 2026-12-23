# Tema 07 — MCP (Model Context Protocol)

## O que é MCP

O **Model Context Protocol** é um padrão aberto para conectar aplicações de LLM a fontes
de contexto e ferramentas externas. Em vez de cada app inventar a sua própria integração,
o MCP define um contrato: um **servidor** publica capacidades e um **cliente** as descobre
e usa, tudo por JSON-RPC. É o "USB-C" das integrações de LLM.

## Servidor e cliente

- **Servidor MCP** — expõe as capacidades. Aqui usamos o `MCPServer` do SDK `mcp` 2.x
  (chamado `FastMCP` na versão 1.x), que transforma funções Python decoradas em
  capacidades do protocolo.
- **Cliente MCP** — conecta-se ao servidor, pergunta o que existe (`list_tools`) e usa
  (`call_tool`, `read_resource`). Quem costuma ser cliente é um app/agente de LLM.

## Tools vs resources

| | O que é | Quem decide usar | Analogia HTTP |
|---|---|---|---|
| **Tool** | uma ação a **executar** (com argumentos e efeito) | o modelo/cliente, dinamicamente | `POST` |
| **Resource** | um conteúdo a **ler** por uma URI | o cliente, ao montar contexto | `GET` |

No exemplo:

- tool `buscar_jogadora(nome)` — executa uma busca e devolve o resumo factual;
- resource `corpus://selecoes` — devolve um panorama das seleções para leitura.

## Transporte stdio

O MCP é agnóstico de transporte. O mais simples para rodar localmente é o **stdio**: o
cliente inicia o servidor como um **subprocesso** e os dois trocam mensagens JSON-RPC por
`stdin`/`stdout`. Não há porta de rede nem servidor HTTP — ideal para ferramentas locais.

No `resumo.py`, o próprio arquivo é as duas pontas: o cliente sobe `python resumo.py
--server` por stdio, lista as tools e chama uma.

## No projeto (`projeto/`)

O **domínio** de futebol (entidades + port `RepositorioDeJogadoras`) não sabe que o MCP
existe. O **servidor MCP** vive em `infrastructure/`, traduzindo as tools/resources do
protocolo em chamadas ao domínio. Assim as regras de futebol são testáveis sem subir o
servidor.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # sobe servidor + cliente MCP via stdio
```
