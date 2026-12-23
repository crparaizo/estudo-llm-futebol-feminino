"""Configuração da KB.

Parâmetros expostos para a usuária ajustar: o modelo de embeddings, o tamanho dos
chunks e o diretório de persistência do Chroma.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosKB:
    modelo_embeddings: str = "nomic-embed-text"
    chunk_size: int = 700
    chunk_overlap: int = 120
    diretorio_persistencia: str = ".chroma"
    nome_colecao: str = "futebol_feminino"
