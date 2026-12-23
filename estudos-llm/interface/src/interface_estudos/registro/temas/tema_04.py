"""Adaptação do Tema 04 — tools e tool-calling."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_main

PASTA = "04-tool"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="04",
        titulo="Tools e tool-calling",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        # Tool-calling determinístico (temperatura fixa 0).
        parametros_configuraveis=["modelo"],
    )
