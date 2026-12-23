# Tema 11 — Skills (capacidades plugáveis)

## O que é uma skill

Uma **skill** é uma capacidade autocontida que o agente pode oferecer: "comparar seleções",
"resumir campanha de Copa", etc. Cada skill empacota o que precisa para executar:

- um **nome** e uma **descrição** (para o despacho saber quando usá-la);
- um **schema de entrada** (os parâmetros que ela aceita — aqui com Pydantic);
- um **prompt** próprio (como ela instrui o LLM).

Skills deixam o sistema **plugável**: adicionar uma capacidade nova é registrar uma skill,
sem mexer no restante do código.

## Registro (registry)

O **RegistroDeSkills** é um catálogo: você registra skills por nome e consulta o que existe.
É o ponto único onde as capacidades são declaradas, o que facilita listar, documentar e
descobrir skills em runtime.

```python
registro = RegistroDeSkills()
registro.registrar(CompararSelecoes())
registro.registrar(ResumirCampanha())
```

## Despacho (dispatch)

O **despachante** recebe um pedido e escolhe qual skill executar. Duas estratégias comuns:

1. **Por nome** — o chamador diz explicitamente a skill (previsível, barato).
2. **Por LLM** — o modelo escolhe a skill a partir das descrições (flexível, custa uma
   chamada).

Este tema usa o despacho **por nome**, com os parâmetros validados pelo schema da skill
antes de executar.

## Skills vs tools

Uma **tool** (tema 04) é uma função pequena que o LLM chama no meio do raciocínio. Uma
**skill** é maior: é uma capacidade de ponta a ponta (prompt + schema + lógica) que entrega
um resultado. Uma skill pode, por dentro, usar várias tools.

## No projeto (`projeto/`)

`Skill` é uma **port** no domínio (nome, schema, `executar`). O `RegistroDeSkills` e o
`Despachante` são o caso de uso. As skills concretas validam a entrada com Pydantic e
delegam a geração de texto para a port `ModeloDeTexto` — cujo adapter ChatOllama vive em
`infrastructure/`. Testável com um modelo fake.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # requer ollama serve + qwen3:0.6b
```
