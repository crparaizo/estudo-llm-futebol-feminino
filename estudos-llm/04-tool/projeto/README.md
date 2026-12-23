# Projeto — Tema 04 (tools e tool-calling)

Laço de tool-calling em arquitetura hexagonal leve. As tools consultam o corpus.

## Estrutura

```
src/futebol_tools/
├── domain/          # ports: Ferramenta, ModeloComFerramentas, PassoDoModelo (sem langchain)
├── application/     # OrquestradorToolCalling (o laço, testável com modelo fake)
├── infrastructure/  # ConsultaTitulos (tool do corpus), OllamaModeloAdapter (bind_tools), config
└── interfaces/      # CLI
tests/               # modelo fake que pede uma tool e depois responde (sem Ollama)
```

O `domain/` define os contratos; o LLM (bind_tools) vive só em `infrastructure/`.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_tools.interfaces.cli
```
