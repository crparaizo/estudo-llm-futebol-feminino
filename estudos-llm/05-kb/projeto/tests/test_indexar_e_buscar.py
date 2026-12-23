"""Testes dos casos de uso com repositório FAKE (sem Chroma/Ollama)."""

from __future__ import annotations

from collections.abc import Iterable

from futebol_kb.application.indexar_e_buscar import BuscarNaKB, IndexarCorpus
from futebol_kb.domain.entidades import Documento, TrechoRecuperado


class RepositorioFake:
    """Satisfaz a port `RepositorioDeConhecimento` com uma busca ingênua em memória."""

    def __init__(self) -> None:
        self._documentos: list[Documento] = []

    def indexar(self, documentos: Iterable[Documento]) -> None:
        self._documentos.extend(documentos)

    def buscar(self, consulta: str, k: int = 2) -> list[TrechoRecuperado]:
        termos = set(consulta.lower().split())
        pontuados = sorted(
            self._documentos,
            key=lambda d: len(termos & set(d.texto.lower().split())),
            reverse=True,
        )
        return [TrechoRecuperado(texto=d.texto, fonte=d.fonte) for d in pontuados[:k]]


DOCS = (
    Documento(texto="O Brasil tem nove títulos da Copa América Feminina.", fonte="corpus"),
    Documento(texto="A Alemanha é bicampeã mundial em 2003 e 2007.", fonte="corpus"),
)


def test_indexar_e_buscar_retorna_trecho_mais_relevante():
    repo = RepositorioFake()
    IndexarCorpus(repo).executar(DOCS)

    trechos = BuscarNaKB(repo).executar("títulos da Copa América do Brasil", k=1)

    assert len(trechos) == 1
    assert "Copa América" in trechos[0].texto
    assert trechos[0].fonte == "corpus"


def test_buscar_respeita_k():
    repo = RepositorioFake()
    IndexarCorpus(repo).executar(DOCS)

    assert len(BuscarNaKB(repo).executar("Brasil", k=2)) == 2
