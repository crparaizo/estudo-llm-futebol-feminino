# Projeto — Tema 08 (LangGraph)

Um `StateGraph` cujo estado é um `TypedDict`. Os nós são **casos de uso** em
`application/`, operando sobre a port `ModeloDeTexto`. O LLM (ChatOllama) é um **adapter**
em `infrastructure/`. O domínio (contexto do corpus + port) não conhece LangGraph/LangChain.

## Estrutura

```
src/futebol_langgraph/
├── domain/          # port ModeloDeTexto + trechos do corpus (não importa langgraph)
├── application/     # grafo.py: StateGraph, nós e aresta condicional
├── infrastructure/  # adapter ChatOllama + ParametrosLLM
└── interfaces/      # cli.py (monta o grafo e invoca)
tests/               # modelo fake, verifica o roteamento condicional
```

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_langgraph.interfaces.cli "Quem é a maior artilheira?"
```

A última linha requer `ollama serve` ativo e o modelo `qwen3:0.6b`.
