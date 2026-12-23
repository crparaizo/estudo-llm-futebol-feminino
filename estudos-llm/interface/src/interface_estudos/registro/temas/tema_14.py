"""Adaptação do Tema 14 — avaliação offline com métricas determinísticas."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_main

PASTA = "14-evaluation"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="14",
        titulo="Avaliação offline com métricas determinísticas",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        # O modelo avaliado responde com temperatura fixa 0.
        parametros_configuraveis=["modelo"],
    )
