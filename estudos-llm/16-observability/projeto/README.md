# Projeto — Tema 16 (Observabilidade local)

O tracer como preocupação **transversal** (cross-cutting): o domínio define a port
`Tracer`; o adapter OpenTelemetry fica isolado em `infrastructure/`, 100% local.

## Estrutura

```
src/futebol_observabilidade/
├── domain/          # ports Tracer/GeradorDeResposta (sem opentelemetry/langchain)
├── application/     # ResponderInstrumentado (abre o span, mede latência, anota atributos)
├── infrastructure/  # OtelTracer (console + traces.jsonl) + OllamaGerador, config
└── interfaces/      # CLI
tests/               # tracer e gerador fake (sem OTel/Ollama)
```

O `traces.jsonl` é gerado em tempo de execução e ignorado pelo git. Nenhum serviço de
tracing pago/remoto (LangSmith, Datadog etc.) é usado.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_observabilidade.interfaces.cli   # precisa de Ollama + qwen3:0.6b
```
