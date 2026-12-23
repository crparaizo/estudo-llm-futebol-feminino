# Projeto — Tema 05 (KB com Chroma + embeddings)

A base de conhecimento encapsulada atrás da port `RepositorioDeConhecimento`, em
arquitetura hexagonal leve. O chunking, os embeddings (`nomic-embed-text`) e o vector
store (Chroma persistente) ficam todos no adapter de `infrastructure/`.

## Estrutura

```
src/futebol_kb/
├── domain/          # entidades (Documento, TrechoRecuperado) + port RepositorioDeConhecimento
│                    # (não importa chromadb/langchain)
├── application/     # casos de uso IndexarCorpus e BuscarNaKB
├── infrastructure/  # ChromaRepositorioDeConhecimento, config, loader do corpus
└── interfaces/      # CLI
tests/               # repositório fake em memória (sem Ollama/Chroma)
```

O diretório de persistência do Chroma (`.chroma/`) é gerado em tempo de execução e
ignorado pelo git.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_kb.interfaces.cli   # precisa de Ollama + nomic-embed-text
```
