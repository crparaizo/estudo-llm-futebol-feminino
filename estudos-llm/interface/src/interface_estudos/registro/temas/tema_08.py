"""Adaptação do Tema 08 — LangGraph (grafos de estado)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "08-langgraph"

# Roteamento determinístico: modelo e temperature.
CAMPOS = ["modelo", "temperature"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="08",
        titulo="LangGraph (grafos de estado)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
    )
