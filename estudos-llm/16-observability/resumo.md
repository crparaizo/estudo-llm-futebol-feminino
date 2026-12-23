# Tema 16 — Observabilidade local com OpenTelemetry

## O problema

Uma aplicação com LLM é uma caixa-preta: quanto tempo cada chamada leva? Qual modelo e
quais parâmetros foram usados? Deu erro? **Observabilidade** responde a isso instrumentando
o código para emitir sinais. Aqui usamos **tracing** com **OpenTelemetry** (OTel), o padrão
aberto de instrumentação.

## Conceitos

- **Span**: a unidade de trabalho rastreada. Uma chamada ao LLM vira um span com início,
  fim (logo, **latência**) e **atributos** (modelo, temperature, nº de caracteres etc.).
- **Trace**: o conjunto de spans de uma operação (aqui, um span por chamada).
- **Exporter**: para onde os spans vão. Usamos dois, ambos **locais**:
  - `ConsoleSpanExporter` — imprime o span no terminal;
  - um `JsonlSpanExporter` próprio — grava cada span como uma linha em `traces.jsonl`.

```
chamada ao LLM ──▶ span { nome, latência, atributos } ──▶ console  +  traces.jsonl
```

## Local vs serviços pagos

Em produção, times costumam enviar os traces para serviços como **LangSmith**, Datadog ou
Jaeger. Este tema é de propósito **100% local**: console + arquivo JSONL, sem conta externa
e sem custo. A API do OpenTelemetry é a mesma; trocar o exporter por um remoto seria o
único passo para integrar um serviço depois. Isso mantém o estudo reprodutível offline.

## No projeto (`projeto/`)

O tracer é uma preocupação **transversal**: o domínio só conhece a port `Tracer` (abrir um
escopo nomeado e anotar atributos), sem importar `opentelemetry`. O caso de uso
`ResponderInstrumentado` abre o span, mede a latência e registra modelo/parâmetros. O
`OtelTracer` (em `infrastructure/`) é o único módulo que toca o OpenTelemetry e configura
os dois exporters locais. Assim, os testes usam um `TracerFake` em memória, sem OTel.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py projeto/tests/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama + qwen3:0.6b; gera traces.jsonl
```
