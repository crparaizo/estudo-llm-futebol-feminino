"""Configuração do modelo e da janela de memória."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosLLM:
    modelo: str = "qwen3:0.6b"
    temperature: float = 0.3
    seed: int = 42


@dataclass
class ParametrosMemoria:
    janela: int = 6  # nº máximo de mensagens mantidas no contexto.
