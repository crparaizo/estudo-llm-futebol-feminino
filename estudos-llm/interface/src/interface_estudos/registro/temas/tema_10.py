"""Adaptação do Tema 10 — padrões de agente (ReAct e Reflection)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_main

PASTA = "10-agent-patterns"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="10",
        titulo="Padrões de agente (ReAct e Reflection)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        # Raciocínio determinístico (temperatura fixa 0).
        parametros_configuraveis=["modelo"],
    )
