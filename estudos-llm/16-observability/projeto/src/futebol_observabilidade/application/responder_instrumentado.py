"""Caso de uso: responder uma pergunta instrumentando a chamada ao LLM.

Abre um span pela port `Tracer`, registra modelo/parâmetros/latência como atributos e
chama o LLM pela port `GeradorDeResposta`. Não conhece OpenTelemetry nem Ollama.
"""

from __future__ import annotations

import time

from futebol_observabilidade.domain.ports import GeradorDeResposta, Tracer


class ResponderInstrumentado:
    """Mede e anota a chamada ao LLM num span, devolvendo a resposta."""

    def __init__(self, gerador: GeradorDeResposta, tracer: Tracer, atributos: dict):
        self._gerador = gerador
        self._tracer = tracer
        self._atributos = atributos

    def executar(self, pergunta: str) -> str:
        with self._tracer.iniciar("chamada_llm") as span:
            for chave, valor in self._atributos.items():
                span.set_attribute(chave, valor)
            span.set_attribute("llm.pergunta", pergunta)

            inicio = time.perf_counter()
            resposta = self._gerador.gerar(pergunta)
            latencia_ms = (time.perf_counter() - inicio) * 1000

            span.set_attribute("llm.latencia_ms", round(latencia_ms, 2))
            span.set_attribute("llm.resposta_chars", len(resposta))
            return resposta
