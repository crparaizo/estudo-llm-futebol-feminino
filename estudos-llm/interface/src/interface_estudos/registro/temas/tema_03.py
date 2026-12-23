"""Adaptação do Tema 03 — saída estruturada (structured output)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_main

PASTA = "03-structured-output"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="03",
        titulo="Saída estruturada (structured output)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        # Extração determinística (temperatura fixa 0): só a escolha do modelo.
        parametros_configuraveis=["modelo"],
    )
