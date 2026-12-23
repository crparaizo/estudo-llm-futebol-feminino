# Projeto — Tema 13 (Dataset de avaliação)

O dataset como domínio: a entidade `ExemploDeAvaliacao` (pydantic) e a port
`RepositorioDeDataset`, com um adapter JSONL isolado em `infrastructure/`.

## Estrutura

```
src/futebol_dataset/
├── domain/          # ExemploDeAvaliacao (pydantic) + port RepositorioDeDataset (sem LLM)
├── application/     # caso de uso CurarDataset (valida e persiste)
├── infrastructure/  # RepositorioJsonl (lê/grava JSONL em disco)
└── interfaces/      # CLI que grava o JSONL versionado em ../data/
tests/               # carga/validação do JSONL (sem Ollama)
```

O JSONL de avaliação é **conteúdo versionado** (fica em `../data/avaliacao.jsonl` no tema),
não um artefato de build.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_dataset.interfaces.cli
```

Este tema não usa Ollama.
