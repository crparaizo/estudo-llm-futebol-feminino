"""Ports do domínio da avaliação.

- `Metrica`: contrato de uma métrica determinística (pontua um exemplo de 0 a 1);
- `ModeloAvaliado`: fornece a resposta do modelo para uma pergunta.

O domínio não conhece Ollama/LangChain: o adapter concreto do modelo vive em
infrastructure/, e as métricas são puras (string -> float).
"""

from __future__ import annotations

from typing import Protocol

from futebol_avaliacao.domain.entidades import ExemploAvaliado


class Metrica(Protocol):
    """Pontua um exemplo avaliado no intervalo [0.0, 1.0]."""

    @property
    def nome(self) -> str:
        ...

    def pontuar(self, exemplo: ExemploAvaliado) -> float:
        ...


class ModeloAvaliado(Protocol):
    """Responde uma pergunta (o modelo sob avaliação, ex.: qwen3:0.6b)."""

    def responder(self, pergunta: str) -> str:
        ...
