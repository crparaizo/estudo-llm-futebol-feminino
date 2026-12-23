"""Adaptação do Tema 16 — observabilidade local com OpenTelemetry."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import (
    PARAMS_GERACAO,
    caminhos,
    executor_main,
)

PASTA = "16-observability"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="16",
        titulo="Observabilidade local com OpenTelemetry",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        parametros_configuraveis=list(PARAMS_GERACAO),
    )
