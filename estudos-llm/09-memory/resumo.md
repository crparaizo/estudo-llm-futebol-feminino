# Tema 09 — Memória de conversa

## O problema

Cada chamada a um LLM é **sem estado**: o modelo não lembra do turno anterior. Para um
chatbot responder "E quantos gols ela tem?" referindo-se à Marta citada antes, precisamos
reenviar o histórico relevante a cada turno. Isso é **memória**.

## Tipos de memória

| Tipo | Como funciona | Custo | Quando usar |
|---|---|---|---|
| **Janela (buffer window)** | manda só as últimas N mensagens | baixo e previsível | conversas curtas; a mais simples |
| **Resumo (summary)** | resume o histórico antigo em um texto e anexa as mensagens recentes | gasta chamadas de LLM para resumir | conversas longas, onde o começo ainda importa |
| **Completa (buffer)** | reenvia tudo | cresce sem limite, estoura o contexto | só para conversas muito curtas |

Este exemplo usa a **janela deslizante** (`JANELA = 6`): simples e com custo limitado.

## Janela vs resumo

- **Janela** descarta o que é antigo. Barato, mas "esquece" o início.
- **Resumo** comprime o antigo num parágrafo. Preserva o essencial do começo ao custo de
  chamadas extras ao LLM e de alguma perda de detalhe.

Na prática combinam-se: resume-se o histórico antigo e mantém-se uma janela das últimas
mensagens cruas.

## Checkpointer (persistência do estado)

No LangGraph, a memória entre turnos vem de um **checkpointer**. O `MemorySaver` guarda o
estado do grafo em memória, indexado por `thread_id`:

```python
app = grafo.compile(checkpointer=MemorySaver())
config = {"configurable": {"thread_id": "conversa-futebol"}}
app.invoke({"mensagens": [HumanMessage("...")]}, config)   # continua a mesma thread
```

Cada `thread_id` é uma conversa isolada. Trocar o id começa do zero. Em produção troca-se
o `MemorySaver` por um checkpointer durável (SQLite, Postgres) sem mudar o resto.

O estado usa `add_messages` para **anexar** mensagens em vez de sobrescrever a lista.

## No projeto (`projeto/`)

A port `MemoriaDeConversa` define `historico(thread)` e `acrescentar(thread, msg)`. O
adapter `MemoriaEmMemoria` implementa isso num dicionário, aplicando a janela. O LLM fica
atrás da port `ModeloDeChat` em `infrastructure/`. Tudo testável sem Ollama.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # requer ollama serve + qwen3:0.6b
```
