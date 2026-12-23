"""CLI: monta o agente (ReAct + Reflection) com os adapters Ollama."""

from __future__ import annotations

import sys

from futebol_agente.application.agente import AgenteComReflexao, AgenteReAct
from futebol_agente.domain.ferramentas_corpus import GolsEmCopas, TitulosCopa
from futebol_agente.infrastructure.config import ParametrosLLM
from futebol_agente.infrastructure.ollama_agente_adapter import (
    OllamaModeloCritico,
    OllamaModeloDeAgente,
)


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    pergunta = " ".join(argv) or (
        "Quantos gols a Marta tem em Copas e quantos títulos o Brasil tem?"
    )

    params = ParametrosLLM()
    react = AgenteReAct(
        modelo=OllamaModeloDeAgente(params),
        ferramentas=[TitulosCopa(), GolsEmCopas()],
    )
    agente = AgenteComReflexao(react=react, critico=OllamaModeloCritico(params))
    print(agente.responder(pergunta))


if __name__ == "__main__":
    main()
