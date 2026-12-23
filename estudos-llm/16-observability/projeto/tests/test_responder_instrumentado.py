"""Testes do caso de uso com tracer e gerador FAKE (sem OpenTelemetry/Ollama)."""

from __future__ import annotations

from contextlib import contextmanager


class EscopoFake:
    """Coleta os atributos setados no span."""

    def __init__(self) -> None:
        self.atributos: dict = {}

    def set_attribute(self, chave, valor) -> None:
        self.atributos[chave] = valor


class TracerFake:
    """Satisfaz a port `Tracer` devolvendo um escopo em memória."""

    def __init__(self) -> None:
        self.ultimo_escopo: EscopoFake | None = None
        self.nome: str | None = None

    @contextmanager
    def iniciar(self, nome: str):
        self.nome = nome
        escopo = EscopoFake()
        self.ultimo_escopo = escopo
        yield escopo


class GeradorFake:
    """Satisfaz a port `GeradorDeResposta` sem chamar o LLM."""

    def gerar(self, pergunta: str) -> str:
        return "Marta, do Brasil, com 17 gols."


def test_caso_registra_atributos_e_latencia():
    from futebol_observabilidade.application.responder_instrumentado import (
        ResponderInstrumentado,
    )

    tracer = TracerFake()
    atributos = {"llm.modelo": "qwen3:0.6b", "llm.param.temperature": 0.2}
    caso = ResponderInstrumentado(GeradorFake(), tracer, atributos)

    resposta = caso.executar("Quem é a maior artilheira das Copas?")

    assert resposta == "Marta, do Brasil, com 17 gols."
    assert tracer.nome == "chamada_llm"
    escopo = tracer.ultimo_escopo
    assert escopo.atributos["llm.modelo"] == "qwen3:0.6b"
    assert escopo.atributos["llm.pergunta"] == "Quem é a maior artilheira das Copas?"
    assert "llm.latencia_ms" in escopo.atributos
    assert escopo.atributos["llm.resposta_chars"] == len(resposta)
