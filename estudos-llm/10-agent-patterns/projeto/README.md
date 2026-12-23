# Projeto — Tema 10 (padrões de agente)

A **política** do agente (laço ReAct + passo de Reflection) fica em `application/`, escrita
só contra ports. As **tools** (consultas ao corpus) e os contratos ficam em `domain/`. O
**LLM** (ChatOllama) é adapter em `infrastructure/`. Assim ReAct e Reflection são testáveis
com um LLM fake roteirizado, sem Ollama.

> Não confundir com o tema 12 (BFA): aqui está o *raciocínio* do agente, não a API que o expõe.

## Estrutura

```
src/futebol_agente/
├── domain/          # tools do corpus + ports (Ferramenta, ModeloDeAgente, ModeloCritico)
├── application/     # AgenteReAct (laço) e AgenteComReflexao (ReAct + crítica)
├── infrastructure/  # adapters ChatOllama (agente com tools + crítico) + config
└── interfaces/      # cli.py (monta tudo e responde)
tests/               # LLM fake roteirizado: valida ReAct e Reflection sem Ollama
```

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_agente.interfaces.cli   # requer ollama serve + qwen3:0.6b
```
