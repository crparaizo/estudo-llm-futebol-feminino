"""Testes de memória de conversa com modelo e memória FAKE/real (sem Ollama).

Verificamos que (1) o histórico é preservado entre turnos e (2) a janela
deslizante limita quantas mensagens chegam ao modelo.
"""

from __future__ import annotations

from collections.abc import Sequence

from futebol_memory.application.conversa import Conversa
from futebol_memory.domain.entidades import Mensagem
from futebol_memory.infrastructure.memoria_em_memoria import MemoriaEmMemoria


class ModeloEco:
    """Devolve quantas mensagens recebeu, para inspecionar a janela."""

    def __init__(self) -> None:
        self.ultimo_historico: list[Mensagem] = []

    def responder(self, historico: Sequence[Mensagem]) -> str:
        self.ultimo_historico = list(historico)
        return f"recebi {len(historico)} mensagens"


def test_memoria_preserva_turnos():
    memoria = MemoriaEmMemoria(janela=10)
    conversa = Conversa(memoria, ModeloEco())

    conversa.responder("t1", "primeira pergunta")
    conversa.responder("t1", "segunda pergunta")

    historico = memoria.historico("t1")
    # 2 perguntas + 2 respostas = 4 mensagens guardadas.
    assert len(historico) == 4
    assert historico[0] == Mensagem("humano", "primeira pergunta")


def test_janela_limita_contexto_enviado_ao_modelo():
    memoria = MemoriaEmMemoria(janela=3)
    modelo = ModeloEco()
    conversa = Conversa(memoria, modelo)

    conversa.responder("t1", "p1")
    conversa.responder("t1", "p2")

    # No 2º turno há 3 mensagens antigas; com a nova pergunta a janela corta em 3.
    assert len(modelo.ultimo_historico) == 3


def test_threads_sao_isoladas():
    memoria = MemoriaEmMemoria(janela=10)
    conversa = Conversa(memoria, ModeloEco())

    conversa.responder("a", "pergunta da thread A")
    conversa.responder("b", "pergunta da thread B")

    assert len(memoria.historico("a")) == 2
    assert len(memoria.historico("b")) == 2
