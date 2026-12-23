"""Ports do domínio da observabilidade.

- `Tracer`: abre um "escopo instrumentado" nomeado, com atributos, medindo a duração.
  É a preocupação TRANSVERSAL (cross-cutting) do tema; o domínio só conhece o contrato.
- `GeradorDeResposta`: responde uma pergunta (o LLM, adapter em infrastructure/).

O domínio NÃO importa opentelemetry nem langchain: o tracer concreto (OTel) e o LLM
(Ollama) vivem em infrastructure/.
"""

from __future__ import annotations

from contextlib import AbstractContextManager
from typing import Any, Protocol


class EscopoInstrumentado(Protocol):
    """Um escopo (span) aberto: aceita atributos enquanto está ativo."""

    def set_attribute(self, chave: str, valor: Any) -> None:
        ...


class Tracer(Protocol):
    """Abre um escopo instrumentado (span) como gerenciador de contexto."""

    def iniciar(self, nome: str) -> AbstractContextManager[EscopoInstrumentado]:
        ...


class GeradorDeResposta(Protocol):
    """Gera a resposta do LLM para uma pergunta."""

    def gerar(self, pergunta: str) -> str:
        ...
