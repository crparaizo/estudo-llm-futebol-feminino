"""Configuração do provedor de LLM.

Os parâmetros de geração ficam reunidos aqui para a usuária aprender a ajustá-los.
Este objeto é passado ao adapter em infrastructure/.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosLLM:
    """Parâmetros de geração do modelo (ver README e resumo.md)."""

    modelo: str = "qwen3:0.6b"  # principal; cabe 100% na GPU
    temperature: float = 0.2
    top_p: float = 0.9
    num_ctx: int = 2048
    num_predict: int = 256
    seed: int = 42

    def como_options(self) -> dict:
        """Formato `options` esperado pelo cliente `ollama`."""
        return {
            "temperature": self.temperature,
            "top_p": self.top_p,
            "num_ctx": self.num_ctx,
            "num_predict": self.num_predict,
            "seed": self.seed,
        }
