"""Configuração do modelo de chat.

Parâmetros expostos para a usuária ajustar; passados ao `ChatOllama` no adapter.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosLLM:
    modelo: str = "qwen3:0.6b"
    temperature: float = 0.2
    top_p: float = 0.9
    num_ctx: int = 2048
    num_predict: int = 256
    seed: int = 42
