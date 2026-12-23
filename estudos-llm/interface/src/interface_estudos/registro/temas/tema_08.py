"""Adaptação do Tema 08 — LangGraph (grafos de estado)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_main

PASTA = "08-langgraph"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="08",
        titulo="LangGraph (grafos de estado)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        # Roteamento determinístico (temperatura fixa 0).
        parametros_configuraveis=["modelo"],
    )
