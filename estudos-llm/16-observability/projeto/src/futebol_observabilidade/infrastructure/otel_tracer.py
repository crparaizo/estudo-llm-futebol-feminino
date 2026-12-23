"""Adapter da port `Tracer` usando OpenTelemetry, 100% LOCAL.

Único módulo que importa opentelemetry. Configura dois exportadores locais — console e
`traces.jsonl` — sem qualquer serviço remoto/pago. É a preocupação transversal isolada
em infrastructure/.
"""

from __future__ import annotations

import json
from contextlib import AbstractContextManager
from pathlib import Path

from opentelemetry import trace
from opentelemetry.sdk.trace import ReadableSpan, TracerProvider
from opentelemetry.sdk.trace.export import (
    ConsoleSpanExporter,
    SimpleSpanProcessor,
    SpanExporter,
    SpanExportResult,
)

from futebol_observabilidade.domain.ports import EscopoInstrumentado


class JsonlSpanExporter(SpanExporter):
    """Grava cada span como uma linha JSON num arquivo local."""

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


class OtelTracer:
    """Implementa `Tracer` com OpenTelemetry e exportadores locais."""

    def __init__(self, arquivo_traces: Path):
        provider = TracerProvider()
        provider.add_span_processor(SimpleSpanProcessor(ConsoleSpanExporter()))
        provider.add_span_processor(
            SimpleSpanProcessor(JsonlSpanExporter(arquivo_traces))
        )
        self._tracer = trace.get_tracer("estudos-llm.tema16", tracer_provider=provider)

    def iniciar(self, nome: str) -> AbstractContextManager[EscopoInstrumentado]:
        return self._tracer.start_as_current_span(nome)
