"""Adaptação do Tema 13 — dataset de avaliação (formato JSONL)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_main

PASTA = "13-dataset"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="13",
        titulo="Dataset de avaliação (formato JSONL)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_main(PASTA),
        # Só gera/valida o JSONL: não chama o Ollama.
        parametros_configuraveis=[],
        usa_ollama=False,
    )
