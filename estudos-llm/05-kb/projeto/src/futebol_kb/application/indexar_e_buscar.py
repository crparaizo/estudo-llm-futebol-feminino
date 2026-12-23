"""Casos de uso da KB: indexar o corpus e buscar trechos relevantes."""

from __future__ import annotations

from collections.abc import Iterable

from futebol_kb.domain.entidades import Documento, TrechoRecuperado
from futebol_kb.domain.ports import RepositorioDeConhecimento


class IndexarCorpus:
    """Indexa um conjunto de documentos na KB."""

    def __init__(self, repositorio: RepositorioDeConhecimento):
        self._repositorio = repositorio

    def executar(self, documentos: Iterable[Documento]) -> None:
        self._repositorio.indexar(documentos)


class BuscarNaKB:
    """Busca os trechos mais parecidos com uma consulta."""

    def __init__(self, repositorio: RepositorioDeConhecimento):
        self._repositorio = repositorio

    def executar(self, consulta: str, k: int = 2) -> list[TrechoRecuperado]:
        return self._repositorio.buscar(consulta, k=k)
