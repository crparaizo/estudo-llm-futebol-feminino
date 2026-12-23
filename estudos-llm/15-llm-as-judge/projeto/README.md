# Projeto — Tema 15 (LLM-as-judge)

O juiz como port `Juiz` do domínio, com adapter Ollama parametrizado por modelo. A regra
central: o juiz (qwen3:4b) é um modelo **distinto e maior** que o avaliado (qwen3:0.6b).

## Estrutura

```
src/futebol_juiz/
├── domain/          # CasoDeJulgamento, Veredito (pydantic) + ports Juiz/ModeloAvaliado (sem LLM)
├── application/     # JulgarRespostas (avaliado responde, juiz dá o veredito)
├── infrastructure/  # OllamaJuiz (with_structured_output) + OllamaModeloAvaliado, config, loader
└── interfaces/      # CLI
tests/               # juiz e avaliado fake (sem Ollama)
```

O modelo de cada papel vem de `ParametrosModelo` na config, então o juiz e o avaliado são
sempre configuráveis e distintos.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_juiz.interfaces.cli   # precisa de Ollama + qwen3:0.6b + qwen3:4b
```
