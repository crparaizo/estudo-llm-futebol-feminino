"""Testes do caso de uso com um adapter FAKE (sem Ollama, sem GPU)."""

from __future__ import annotations

from futebol_llm.application.responder_pergunta_factual import ResponderPerguntaFactual
from futebol_llm.domain.entidades import FatoHistorico


class GeradorFake:
    """Adapter fake que satisfaz a port `GeradorDeTexto`.

    Em vez de chamar o LLM, devolve o próprio prompt recebido, o que nos permite
    verificar que o contexto do corpus foi montado e passado corretamente.
    """

    def __init__(self) -> None:
        self.ultima_instrucao: str | None = None
        self.ultimo_prompt: str | None = None

    def gerar(self, instrucao_sistema: str, prompt_usuario: str) -> str:
        self.ultima_instrucao = instrucao_sistema
        self.ultimo_prompt = prompt_usuario
        return "resposta-fake"


FATOS = (
    FatoHistorico(texto="Marta tem 17 gols em Copas.", fonte="Wikipedia"),
)


def test_executar_devolve_resposta_do_gerador():
    fake = GeradorFake()
    caso = ResponderPerguntaFactual(fake, FATOS)

    resultado = caso.executar("Quem é a maior artilheira?")

    assert resultado == "resposta-fake"


def test_contexto_inclui_fatos_e_fonte():
    fake = GeradorFake()
    caso = ResponderPerguntaFactual(fake, FATOS)

    caso.executar("Quem é a maior artilheira?")

    assert "Marta tem 17 gols em Copas." in fake.ultimo_prompt
    assert "Wikipedia" in fake.ultimo_prompt
    assert "Quem é a maior artilheira?" in fake.ultimo_prompt
