"""Adaptação do Tema 14 — avaliação offline com métricas determinísticas."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "14-evaluation"

# O modelo avaliado responde: modelo, temperature e num_ctx.
CAMPOS = ["modelo", "temperature", "num_ctx"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="14",
        titulo="Avaliação offline com métricas determinísticas",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
    )
