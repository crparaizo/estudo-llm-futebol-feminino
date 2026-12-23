"""Adaptação do Tema 06 — RAG (Retrieval-Augmented Generation)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import (
    PARAMS_GERACAO,
    caminhos,
    executor_main,
)

PASTA = "06-rag"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="06",
        titulo="RAG (Retrieval-Augmented Generation)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        parametros_configuraveis=list(PARAMS_GERACAO),
    )
