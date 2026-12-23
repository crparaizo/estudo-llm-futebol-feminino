# Projeto — Tema 11 (skills)

`Skill` é uma **port** (nome, descrição, `executar`). O `RegistroDeSkills` e o `Despachante`
são **casos de uso** em `application/`, junto das skills concretas, que validam a entrada
com Pydantic e delegam a geração de texto à port `ModeloDeTexto`. O adapter ChatOllama fica
em `infrastructure/`. Nada no domínio conhece o provider de LLM.

## Estrutura

```
src/futebol_skills/
├── domain/          # ports Skill e ModeloDeTexto (não importa langchain)
├── application/     # RegistroDeSkills, Despachante e as skills concretas (schema Pydantic)
├── infrastructure/  # adapter ChatOllama + config
└── interfaces/      # cli.py (registra e despacha)
tests/               # modelo fake: valida despacho, schema e descoberta (sem Ollama)
```

- skill `comparar_selecoes(selecao_a, selecao_b)`
- skill `resumir_campanha(selecao, ano)`

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_skills.interfaces.cli   # requer ollama serve + qwen3:0.6b
```
