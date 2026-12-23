"""Ports do domínio do LLM-as-judge.

- `Juiz`: emite um `Veredito` para um `CasoDeJulgamento` (o modelo maior);
- `ModeloAvaliado`: responde uma pergunta (o modelo menor).

Ambos são implementados por adapters Ollama em infrastructure/, parametrizados por
MODELO — garantindo que o juiz (qwen3:4b) seja distinto do avaliado (qwen3:0.6b).
O domínio não importa ollama/langchain.
"""

from __future__ import annotations

from typing import Protocol

from futebol_juiz.domain.modelos import CasoDeJulgamento, Veredito


class Juiz(Protocol):
    """Avalia uma resposta contra o gabarito e devolve um `Veredito`."""

    def julgar(self, caso: CasoDeJulgamento) -> Veredito:
        ...


class ModeloAvaliado(Protocol):
    """Responde uma pergunta (o modelo sob julgamento)."""

    def responder(self, pergunta: str) -> str:
        ...
