"""Adaptação do Tema 05 — base de conhecimento (KB) com embeddings."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_main

PASTA = "05-kb"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="05",
        titulo="Base de conhecimento (KB) com embeddings",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        # Usa o Ollama (modelo de embeddings nomic-embed-text), mas embeddings não
        # têm parâmetros de geração (temperature/top_p não se aplicam): sem params.
        executor=executor_main(PASTA),
        parametros_configuraveis=[],
        aviso="Este tema usa o modelo de embeddings e não expõe parâmetros de geração.",
    )
