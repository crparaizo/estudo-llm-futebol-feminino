"""Adapter concreto da port `GeradorDeTexto` usando o cliente CRU `ollama`.

Este é o ÚNICO módulo do projeto que importa `ollama`. Se um dia você trocar de
provedor, só este arquivo muda — o domínio e a aplicação ficam intactos.
"""

from __future__ import annotations

import ollama

from futebol_llm.infrastructure.config import ParametrosLLM


class OllamaChatAdapter:
    """Implementa `GeradorDeTexto` via `ollama.chat`."""

    def __init__(self, params: ParametrosLLM | None = None):
        self._params = params or ParametrosLLM()

    def gerar(self, instrucao_sistema: str, prompt_usuario: str) -> str:
        resposta = ollama.chat(
            model=self._params.modelo,
            messages=[
                {"role": "system", "content": instrucao_sistema},
                {"role": "user", "content": prompt_usuario},
            ],
            options=self._params.como_options(),
        )
        return resposta["message"]["content"]
