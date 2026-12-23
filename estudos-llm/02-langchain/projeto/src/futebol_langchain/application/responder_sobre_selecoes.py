"""Caso de uso: responder perguntas sobre seleções usando o corpus como contexto."""

from __future__ import annotations

from collections.abc import Iterable

from futebol_langchain.domain.entidades import FatoHistorico
from futebol_langchain.domain.ports import AssistenteFutebol


class ResponderSobreSelecoes:
    """Monta o contexto a partir dos fatos e delega a geração ao assistente."""

    def __init__(self, assistente: AssistenteFutebol, fatos: Iterable[FatoHistorico]):
        self._assistente = assistente
        self._fatos = tuple(fatos)

    def executar(self, pergunta: str) -> str:
        contexto = "\n".join(f"- {f.texto} (fonte: {f.fonte})" for f in self._fatos)
        return self._assistente.responder(contexto, pergunta)
