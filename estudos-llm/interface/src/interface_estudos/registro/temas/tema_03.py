"""Adaptação do Tema 03 — saída estruturada (structured output)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "03-structured-output"

# Extração determinística (temperatura fixa 0): modelo, temperature e num_ctx.
CAMPOS = ["modelo", "temperature", "num_ctx"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="03",
        titulo="Saída estruturada (structured output)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
    )
