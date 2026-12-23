"""Testes do caso de uso com assistente FAKE (sem LangChain/Ollama)."""

from __future__ import annotations

from futebol_langchain.application.responder_sobre_selecoes import ResponderSobreSelecoes
from futebol_langchain.domain.entidades import FatoHistorico


class AssistenteFake:
    """Satisfaz a port `AssistenteFutebol` sem chamar o LLM."""

    def __init__(self) -> None:
        self.ultimo_contexto: str | None = None
        self.ultima_pergunta: str | None = None

    def responder(self, contexto: str, pergunta: str) -> str:
        self.ultimo_contexto = contexto
        self.ultima_pergunta = pergunta
        return "resposta-fake"


FATOS = (
    FatoHistorico(texto="O Brasil sediará a Copa de 2027.", fonte="Wikipedia"),
)


def test_executar_delega_ao_assistente():
    fake = AssistenteFake()
    caso = ResponderSobreSelecoes(fake, FATOS)

    assert caso.executar("Onde será a Copa de 2027?") == "resposta-fake"


def test_contexto_monta_fatos_com_fonte():
    fake = AssistenteFake()
    caso = ResponderSobreSelecoes(fake, FATOS)

    caso.executar("Onde será a Copa de 2027?")

    assert "O Brasil sediará a Copa de 2027." in fake.ultimo_contexto
    assert "Wikipedia" in fake.ultimo_contexto
