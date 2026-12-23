"""Configuração dos dois modelos: avaliado (menor) e juiz (maior).

Modelos SEPARADOS e configuráveis, para que o juiz não julgue a si mesmo.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosModelo:
    """Parâmetros de um modelo Ollama (reutilizado pelo avaliado e pelo juiz)."""

    modelo: str
    temperature: float = 0.0
    num_ctx: int = 2048
    num_predict: int = 256
    seed: int = 42


@dataclass
class ParametrosJulgamento:
    """Os dois modelos do tema: o avaliado é menor, o juiz é maior e distinto."""

    avaliado: ParametrosModelo = None  # type: ignore[assignment]
    juiz: ParametrosModelo = None  # type: ignore[assignment]

    def __post_init__(self) -> None:
        if self.avaliado is None:
            self.avaliado = ParametrosModelo(modelo="qwen3:0.6b")
        if self.juiz is None:
            self.juiz = ParametrosModelo(modelo="qwen3:4b", num_ctx=4096)
