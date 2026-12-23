# Projeto — Tema 03 (saída estruturada)

Extração de uma `FichaJogadora` tipada a partir de texto, em arquitetura hexagonal leve.

## Estrutura

```
src/futebol_extracao/
├── domain/          # modelo pydantic FichaJogadora + port ExtratorDeFicha
├── application/     # caso de uso ExtrairFichaJogadora
├── infrastructure/  # OllamaExtratorAdapter (with_structured_output), config
└── interfaces/      # CLI
tests/               # extrator fake (sem Ollama)
```

O `domain/` usa pydantic (validação de dados), mas NÃO importa ollama/langchain — o
provedor fica em `infrastructure/`.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_extracao.interfaces.cli
```
