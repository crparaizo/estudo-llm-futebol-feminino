"""Configuração do modelo para extração estruturada."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosLLM:
    modelo: str = "qwen3:0.6b"
    # Extração pede saída estável: temperatura baixa.
    temperature: float = 0.0
    num_ctx: int = 2048
    seed: int = 42
