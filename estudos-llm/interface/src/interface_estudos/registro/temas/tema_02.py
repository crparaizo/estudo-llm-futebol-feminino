"""Adaptação do Tema 02 — LangChain básico com Ollama (LCEL)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import (
    PARAMS_GERACAO,
    caminhos,
    executor_parametrizado,
)

PASTA = "02-langchain"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="02",
        titulo="LangChain básico com Ollama (LCEL)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", list(PARAMS_GERACAO)),
        parametros_configuraveis=list(PARAMS_GERACAO),
    )
