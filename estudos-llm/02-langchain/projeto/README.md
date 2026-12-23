# Projeto — Tema 02 (LangChain + LCEL)

A chain `prompt | llm | parser` encapsulada atrás da port `AssistenteFutebol`, em
arquitetura hexagonal leve.

## Estrutura

```
src/futebol_langchain/
├── domain/          # entidades + port AssistenteFutebol (não importa langchain)
├── application/     # caso de uso ResponderSobreSelecoes
├── infrastructure/  # LangChainOllamaAdapter (a chain LCEL), config, fatos
└── interfaces/      # CLI
tests/               # assistente fake (sem Ollama)
```

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_langchain.interfaces.cli
```
