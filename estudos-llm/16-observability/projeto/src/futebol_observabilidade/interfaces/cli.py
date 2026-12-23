"""CLI: monta tracer + gerador e responde uma pergunta instrumentada."""

from __future__ import annotations

from pathlib import Path

from futebol_observabilidade.application.responder_instrumentado import (
    ResponderInstrumentado,
)
from futebol_observabilidade.infrastructure.config import ParametrosObservabilidade
from futebol_observabilidade.infrastructure.ollama_gerador import OllamaGerador
from futebol_observabilidade.infrastructure.otel_tracer import OtelTracer

# .../16-observability/projeto/src/futebol_observabilidade/interfaces/cli.py
#   -> .../16-observability/projeto/
_RAIZ_PROJETO = Path(__file__).resolve().parents[4]


def main() -> None:
    config = ParametrosObservabilidade()
    tracer = OtelTracer(_RAIZ_PROJETO / config.arquivo_traces)
    gerador = OllamaGerador(config.llm)

    caso = ResponderInstrumentado(gerador, tracer, config.llm.como_atributos())
    pergunta = "Quem é a maior artilheira da história das Copas do Mundo?"
    resposta = caso.executar(pergunta)

    print(f"\nResposta: {resposta.strip()[:200]}")
    print(f"Trace gravado em: {_RAIZ_PROJETO / config.arquivo_traces}")


if __name__ == "__main__":
    main()
