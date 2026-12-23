"""Adaptação do Tema 09 — memória de conversa."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "09-memory"

# O cliente do tema expõe só modelo e temperature.
CAMPOS = ["modelo", "temperature"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="09",
        titulo="Memória de conversa",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
    )
