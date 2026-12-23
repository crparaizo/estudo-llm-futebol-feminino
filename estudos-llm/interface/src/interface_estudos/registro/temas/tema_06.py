"""Adaptação do Tema 06 — RAG (Retrieval-Augmented Generation)."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "06-rag"

# A geração é parametrizável; os embeddings (nomic-embed-text) não.
CAMPOS = ["modelo", "temperature", "top_p", "num_ctx"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="06",
        titulo="RAG (Retrieval-Augmented Generation)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
    )
