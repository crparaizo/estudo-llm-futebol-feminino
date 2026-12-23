"""CLI: monta as dependências e roda o orquestrador de tool-calling."""

from __future__ import annotations

import sys

from futebol_tools.application.orquestrador_tool_calling import OrquestradorToolCalling
from futebol_tools.infrastructure.config import ParametrosLLM
from futebol_tools.infrastructure.ferramentas_corpus import ConsultaTitulos
from futebol_tools.infrastructure.ollama_modelo_adapter import OllamaModeloAdapter


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    pergunta = " ".join(argv) or "Quantos títulos de Copa do Mundo a Espanha tem?"

    orquestrador = OrquestradorToolCalling(
        modelo=OllamaModeloAdapter(ParametrosLLM()),
        ferramentas=[ConsultaTitulos()],
    )
    print(orquestrador.executar(pergunta))


if __name__ == "__main__":
    main()
