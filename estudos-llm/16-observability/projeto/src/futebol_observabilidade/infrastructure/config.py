"""Configuração do LLM e do destino local dos traces."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ParametrosLLM:
    modelo: str = "qwen3:0.6b"
    temperature: float = 0.2
    num_ctx: int = 2048
    num_predict: int = 256
    seed: int = 42

    def como_atributos(self) -> dict:
        """Parâmetros formatados como atributos de span (prefixo llm.*)."""
        return {
            "llm.modelo": self.modelo,
            "llm.param.temperature": self.temperature,
            "llm.param.num_ctx": self.num_ctx,
            "llm.param.num_predict": self.num_predict,
            "llm.param.seed": self.seed,
        }


@dataclass
class ParametrosObservabilidade:
    arquivo_traces: str = "traces.jsonl"
    llm: ParametrosLLM = field(default_factory=ParametrosLLM)
