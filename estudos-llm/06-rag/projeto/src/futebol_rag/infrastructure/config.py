"""Configuração do RAG: parâmetros do retrieval e do modelo de chat."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosRAG:
    # Retrieval (KB do tema 05).
    modelo_embeddings: str = "nomic-embed-text"
    chunk_size: int = 700
    chunk_overlap: int = 120
    diretorio_persistencia: str = ".chroma"
    nome_colecao: str = "futebol_feminino"
    k: int = 2
    # Geração (chat do tema 02).
    modelo_chat: str = "qwen3:0.6b"
    temperature: float = 0.2
    top_p: float = 0.9
    num_ctx: int = 2048
    num_predict: int = 256
    seed: int = 42
