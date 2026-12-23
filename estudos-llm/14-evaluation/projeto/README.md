# Projeto — Tema 14 (Avaliação offline)

As métricas como ports puras do domínio (`Metrica`) e o `Avaliador` como caso de uso.
O modelo sob avaliação fica atrás da port `ModeloAvaliado`, com adapter Ollama em
`infrastructure/`.

## Estrutura

```
src/futebol_avaliacao/
├── domain/          # entidades + ports Metrica/ModeloAvaliado + métricas puras (sem LLM)
├── application/     # Avaliador (loop de avaliação + agregação)
├── infrastructure/  # OllamaModelo (qwen3:0.6b), config, loader do JSONL do tema 13
└── interfaces/      # CLI com relatório rich
tests/               # métricas e Avaliador com ModeloFake (sem Ollama)
```

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_avaliacao.interfaces.cli   # precisa de Ollama + qwen3:0.6b
```
