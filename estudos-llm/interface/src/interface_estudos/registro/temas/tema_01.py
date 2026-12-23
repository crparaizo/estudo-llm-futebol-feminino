"""Adaptação do Tema 01 — LLM local com o cliente cru ``ollama``."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import (
    PARAMS_GERACAO,
    caminhos,
    executor_parametrizado,
)

PASTA = "01-llm-ollama"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="01",
        titulo="LLM local com o cliente cru ollama",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "executar", list(PARAMS_GERACAO)),
        parametros_configuraveis=list(PARAMS_GERACAO),
    )
