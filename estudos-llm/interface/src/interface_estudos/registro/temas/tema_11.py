"""Adaptação do Tema 11 — skills (capacidades plugáveis)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "11-skills"

# O cliente das skills expõe só modelo e temperature.
CAMPOS = ["modelo", "temperature"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="11",
        titulo="Skills (capacidades plugáveis)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
    )
