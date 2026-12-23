"""Adaptação do Tema 16 — observabilidade local com OpenTelemetry."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "16-observability"

# Parâmetros registrados nos atributos do span: modelo, temperature e num_ctx.
CAMPOS = ["modelo", "temperature", "num_ctx"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="16",
        titulo="Observabilidade local com OpenTelemetry",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
    )
