"""Resumo executável — Tema 16: observabilidade local com OpenTelemetry.

Em produção, precisamos SABER o que o LLM está fazendo: quanto tempo cada chamada
levou, qual modelo e quais parâmetros foram usados, se deu erro. Instrumentamos a
chamada com OpenTelemetry e geramos um SPAN por chamada.

    chamada ao LLM  ──▶  span { nome, latência, atributos (modelo, temperature, ...) }
                          exportado para:
                            • console (leitura imediata)
                            • traces.jsonl (arquivo LOCAL, inspecionável depois)

Tudo é LOCAL: nenhum serviço pago/remoto (LangSmith, Datadog etc.). Exportamos para o
console e para um arquivo `traces.jsonl` no próprio tema. A usuária aprende os conceitos
(span, atributo, latência) sem precisar de conta em serviço externo.

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

import json
import time
from pathlib import Path

from opentelemetry import trace
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
    SpanExporter,
    SpanExportResult,
)

from langchain_ollama import ChatOllama

MODELO = "qwen3:0.6b"
ARQUIVO_TRACES = Path(__file__).resolve().parent / "traces.jsonl"

# Parâmetros do LLM que vamos registrar como atributos do span.
PARAMETROS = {"temperature": 0.2, "num_ctx": 2048, "seed": 42}


class JsonlSpanExporter(SpanExporter):
    """Exportador LOCAL: grava cada span como uma linha JSON em traces.jsonl.

    Registra nome, duração em ms, status e atributos (modelo, parâmetros, latência).
    """

    def __init__(self, caminho: Path):
        self._caminho = caminho
        self._caminho.write_text("", encoding="utf-8")

    def export(self, spans: tuple[ReadableSpan, ...]) -> SpanExportResult:
        with self._caminho.open("a", encoding="utf-8") as arquivo:
            for span in spans:
                duracao_ms = (span.end_time - span.start_time) / 1_000_000
                registro = {
                    "nome": span.name,
                    "duracao_ms": round(duracao_ms, 2),
                    "status": span.status.status_code.name,
                    "atributos": dict(span.attributes or {}),
                }
                arquivo.write(json.dumps(registro, ensure_ascii=False) + "\n")
        return SpanExportResult.SUCCESS


def configurar_tracer() -> trace.Tracer:
    """Monta o provider com dois exportadores locais: console + JSONL."""
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
    provider.add_span_processor(SimpleSpanProcessor(JsonlSpanExporter(ARQUIVO_TRACES)))
    trace.set_tracer_provider(provider)
    return trace.get_tracer("estudos-llm.tema16")


def main(overrides: dict | None = None) -> None:
    tracer = configurar_tracer()
    # ``overrides=None`` preserva os defaults. Chaves aceitas: modelo, temperature,
    # num_ctx; as demais chaves (exceto 'modelo') são mescladas nos parâmetros.
    overrides = overrides or {}
    parametros = {**PARAMETROS}
    parametros.update({k: v for k, v in overrides.items() if k != "modelo"})
    modelo = overrides.get("modelo", MODELO)
    llm = ChatOllama(model=modelo, **parametros)
    pergunta = "Quem é a maior artilheira da história das Copas do Mundo?"

    with tracer.start_as_current_span("chamada_llm") as span:
        span.set_attribute("llm.modelo", modelo)
        for chave, valor in parametros.items():
            span.set_attribute(f"llm.param.{chave}", valor)
        span.set_attribute("llm.pergunta", pergunta)

        inicio = time.perf_counter()
        resposta = llm.invoke(pergunta)
        latencia_ms = (time.perf_counter() - inicio) * 1000

        span.set_attribute("llm.latencia_ms", round(latencia_ms, 2))
        span.set_attribute("llm.resposta_chars", len(resposta.content))

    print(f"\nResposta: {resposta.content.strip()[:200]}")
    print(f"Trace gravado em: {ARQUIVO_TRACES}")


if __name__ == "__main__":
    main()
