"""Status do Ollama local, consultado pelo endpoint ``/api/tags``.

As duas funções têm timeout curto e capturam QUALQUER exceção: nunca lançam.
Servem para a UI decidir se mostra um aviso de "Ollama offline".
"""

from __future__ import annotations

import httpx

BASE_URL_PADRAO = "http://127.0.0.1:11434"


def ollama_disponivel(base_url: str = BASE_URL_PADRAO, timeout: float = 1.5) -> bool:
    """Diz se o Ollama local responde no endpoint ``/api/tags``.

    Devolve ``False`` para qualquer falha (conexão recusada, timeout, HTTP != 2xx).
    """
    try:
        resposta = httpx.get(f"{base_url}/api/tags", timeout=timeout)
        resposta.raise_for_status()
        return True
    except Exception:
        return False


def modelos_instalados(base_url: str = BASE_URL_PADRAO, timeout: float = 1.5) -> list[str]:
    """Lista os nomes dos modelos instalados no Ollama local.

    Devolve ``[]`` para qualquer falha (Ollama fora, timeout, resposta inesperada).
    """
    try:
        resposta = httpx.get(f"{base_url}/api/tags", timeout=timeout)
        resposta.raise_for_status()
        dados = resposta.json()
        return [modelo["name"] for modelo in dados.get("models", [])]
    except Exception:
        return []
