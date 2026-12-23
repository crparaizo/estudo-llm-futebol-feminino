"""Caso de uso ResponderComRAG: compõe retrieval (tema 05) + geração (tema 02).

Orquestra as três etapas do RAG — retrieve, augment, generate — sem conhecer Chroma
nem Ollama; só as ports do domínio.
"""

from __future__ import annotations

from futebol_rag.domain.entidades import RespostaRAG, TrechoRecuperado
from futebol_rag.domain.ports import GeradorDeResposta, Retriever


class ResponderComRAG:
    """Responde uma pergunta buscando contexto na KB e gerando com o LLM."""

    def __init__(self, retriever: Retriever, gerador: GeradorDeResposta, k: int = 2):
        self._retriever = retriever
        self._gerador = gerador
        self._k = k

    def executar(self, pergunta: str) -> RespostaRAG:
        # RETRIEVE
        trechos = self._retriever.recuperar(pergunta, k=self._k)
        # AUGMENT
        contexto = self._montar_contexto(trechos)
        # GENERATE
        resposta = self._gerador.gerar(contexto, pergunta)
        return RespostaRAG(resposta=resposta, trechos=tuple(trechos))

    @staticmethod
    def _montar_contexto(trechos: list[TrechoRecuperado]) -> str:
        return "\n\n".join(f"{t.texto}\n(fonte: {t.fonte})" for t in trechos)
