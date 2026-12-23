"""Configuração do modelo avaliado (parâmetros do LLM ajustáveis)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosModelo:
    modelo: str = "qwen3:0.6b"
    temperature: float = 0.0
    num_ctx: int = 2048
    num_predict: int = 256
    seed: int = 42
