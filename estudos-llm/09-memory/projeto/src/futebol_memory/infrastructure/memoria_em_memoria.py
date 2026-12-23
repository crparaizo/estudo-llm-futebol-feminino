"""Adapter de `MemoriaDeConversa`: armazenamento em memória com janela deslizante.

Guarda o histórico completo internamente, mas `historico()` devolve só as últimas
`janela` mensagens — é a memória de janela do tema. Trocar por um backend durável
(SQLite, Redis) é só reimplementar esta classe.
"""

from __future__ import annotations

from futebol_memory.domain.entidades import Mensagem


class MemoriaEmMemoria:
    """Implementa `MemoriaDeConversa` com um dicionário por thread."""

    def __init__(self, janela: int = 6):
        self._janela = janela
        self._threads: dict[str, list[Mensagem]] = {}

    def historico(self, thread: str) -> list[Mensagem]:
        mensagens = self._threads.get(thread, [])
        return mensagens[-self._janela :]

    def acrescentar(self, thread: str, mensagem: Mensagem) -> None:
        self._threads.setdefault(thread, []).append(mensagem)
