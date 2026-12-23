"""Parâmetros de geração do LLM.

Espelha a dataclass ``ParametrosLLM`` do tema 01 (``01-llm-ollama/resumo.py``):
os mesmos campos e o mesmo método ``como_options()`` que gera o dicionário
``options`` esperado pelo cliente ``ollama`` / ``langchain-ollama``.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ParametrosLLM:
    """Config de geração do LLM, ajustável pela interface.

    - ``modelo``: nome do modelo no Ollama (padrão: o modelo PRINCIPAL do estudo);
    - ``temperature``: aleatoriedade (0.0 = determinístico);
    - ``top_p``: amostragem por núcleo;
    - ``num_ctx``: tamanho da janela de contexto (tokens);
    - ``num_predict``: máximo de tokens gerados na resposta.
    """

    modelo: str = "qwen3:0.6b"
    temperature: float = 0.2
    top_p: float = 0.9
    num_ctx: int = 2048
    num_predict: int = 256

    def como_options(self) -> dict:
        """Converte para o formato ``options`` do cliente ``ollama``."""
        return {
            "temperature": self.temperature,
            "top_p": self.top_p,
            "num_ctx": self.num_ctx,
            "num_predict": self.num_predict,
        }
