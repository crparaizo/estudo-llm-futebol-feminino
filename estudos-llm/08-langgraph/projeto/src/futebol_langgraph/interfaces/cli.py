"""CLI: monta o grafo com o adapter Ollama e invoca o fluxo."""

from __future__ import annotations

import sys

from futebol_langgraph.application.grafo import montar_grafo
from futebol_langgraph.infrastructure.config import ParametrosLLM
from futebol_langgraph.infrastructure.ollama_modelo_adapter import OllamaModeloAdapter


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    pergunta = " ".join(argv) or "Quantos títulos de Copa do Mundo a Espanha tem?"

    app = montar_grafo(OllamaModeloAdapter(ParametrosLLM()))
    estado_final = app.invoke({"pergunta": pergunta})
    print(f"[{estado_final['categoria']}] {estado_final['resposta']}")


if __name__ == "__main__":
    main()
