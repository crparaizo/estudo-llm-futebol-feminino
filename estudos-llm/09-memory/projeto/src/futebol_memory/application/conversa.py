"""Caso de uso: conduzir um turno de conversa com memória.

A cada turno: grava a fala do humano na memória, lê o histórico (já com a janela
aplicada pelo adapter), pede a resposta ao modelo e grava a resposta. Depende só
das ports, então roda com fakes nos testes.
"""

from __future__ import annotations

from futebol_memory.domain.entidades import Mensagem
from futebol_memory.domain.ports import MemoriaDeConversa, ModeloDeChat


class Conversa:
    """Orquestra turnos de uma conversa, preservando a memória por thread."""

    def __init__(self, memoria: MemoriaDeConversa, modelo: ModeloDeChat):
        self._memoria = memoria
        self._modelo = modelo

    def responder(self, thread: str, pergunta: str) -> str:
        self._memoria.acrescentar(thread, Mensagem("humano", pergunta))
        historico = self._memoria.historico(thread)
        resposta = self._modelo.responder(historico)
        self._memoria.acrescentar(thread, Mensagem("assistente", resposta))
        return resposta
