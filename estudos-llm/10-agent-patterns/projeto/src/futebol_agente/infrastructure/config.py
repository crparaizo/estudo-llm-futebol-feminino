"""Configuração do modelo para o agente."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosLLM:
    modelo: str = "qwen3:0.6b"
    temperature: float = 0.0
    seed: int = 42
