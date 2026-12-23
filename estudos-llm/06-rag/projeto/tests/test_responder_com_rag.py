"""Testes do caso de uso RAG com retriever e gerador FAKE (sem Chroma/Ollama)."""

from __future__ import annotations

from futebol_rag.application.responder_com_rag import ResponderComRAG
from futebol_rag.domain.entidades import TrechoRecuperado


class RetrieverFake:
    """Satisfaz a port `Retriever` devolvendo trechos fixos."""

    def __init__(self, trechos: list[TrechoRecuperado]) -> None:
        self._trechos = trechos
        self.ultima_pergunta: str | None = None

    def recuperar(self, pergunta: str, k: int = 2) -> list[TrechoRecuperado]:
        self.ultima_pergunta = pergunta
        return self._trechos[:k]


class GeradorFake:
    """Satisfaz a port `GeradorDeResposta` sem chamar o LLM."""

    def __init__(self) -> None:
        self.ultimo_contexto: str | None = None

    def gerar(self, contexto: str, pergunta: str) -> str:
        self.ultimo_contexto = contexto
        return "resposta-fake"


TRECHOS = [
    TrechoRecuperado(
        texto="O Brasil tem nove títulos da Copa América Feminina.",
        fonte="shared/corpus/futebol_feminino.md",
    ),
    TrechoRecuperado(texto="A Alemanha é bicampeã mundial.", fonte="corpus"),
]


def test_rag_retorna_resposta_e_trechos():
    retriever = RetrieverFake(TRECHOS)
    caso = ResponderComRAG(retriever, GeradorFake(), k=2)

    resultado = caso.executar("Quantos títulos da Copa América o Brasil tem?")

    assert resultado.resposta == "resposta-fake"
    assert len(resultado.trechos) == 2
    assert retriever.ultima_pergunta is not None


def test_contexto_inclui_trechos_e_fonte():
    gerador = GeradorFake()
    caso = ResponderComRAG(RetrieverFake(TRECHOS), gerador, k=1)

    caso.executar("Copa América Brasil")

    assert "nove títulos da Copa América" in gerador.ultimo_contexto
    assert "shared/corpus/futebol_feminino.md" in gerador.ultimo_contexto
