# Projeto — Tema 09 (memória de conversa)

A port `MemoriaDeConversa` abstrai onde o histórico fica guardado; o adapter
`MemoriaEmMemoria` implementa a **janela deslizante** num dicionário por `thread`. O LLM
fica atrás da port `ModeloDeChat` em `infrastructure/`. O caso de uso `Conversa` orquestra
cada turno (gravar pergunta → ler histórico → responder → gravar resposta).

## Estrutura

```
src/futebol_memory/
├── domain/          # entidade Mensagem + ports MemoriaDeConversa, ModeloDeChat
├── application/     # Conversa: um turno com memória
├── infrastructure/  # MemoriaEmMemoria (janela) + adapter ChatOllama + config
└── interfaces/      # cli.py (conversa de dois turnos)
tests/               # memória real em memória + modelo fake (sem Ollama)
```

O `resumo.py` do tema usa o `MemorySaver` (checkpointer do LangGraph) por `thread_id`;
aqui no projeto a mesma ideia aparece isolada atrás da port, para ficar testável.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_memory.interfaces.cli   # requer ollama serve + qwen3:0.6b
```
