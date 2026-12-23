"""Configuração do modelo para as skills."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosLLM:
    modelo: str = "qwen3:0.6b"
    temperature: float = 0.2
    seed: int = 42
