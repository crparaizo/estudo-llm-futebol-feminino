"""Ports (interfaces) do domínio.

Uma *port* declara o que a aplicação precisa, sem dizer como é feito. O adapter
concreto (em infrastructure/) é quem implementa falando com o Ollama. Assim o
domínio NUNCA importa ollama/langchain e continua testável sem GPU.
"""

from __future__ import annotations

from typing import Protocol


class GeradorDeTexto(Protocol):
    """Gera texto a partir de uma instrução de sistema e um prompt do usuário."""

    def gerar(self, instrucao_sistema: str, prompt_usuario: str) -> str:
        """Devolve a resposta do modelo como texto simples."""
        ...
