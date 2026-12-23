"""Caso de uso: responder uma pergunta factual sobre seleções.

Orquestra o domínio (fatos) e a port `GeradorDeTexto`. Não sabe qual provedor
de LLM está por trás — recebe a port pronta por injeção de dependência.
"""

from __future__ import annotations

from collections.abc import Iterable

from futebol_llm.domain.entidades import FatoHistorico
from futebol_llm.domain.ports import GeradorDeTexto

_INSTRUCAO_SISTEMA = (
    "Você responde em português do Brasil, de forma curta e factual, usando SOMENTE "
    "o contexto fornecido. Se a resposta não estiver no contexto, diga que não sabe."
)


class ResponderPerguntaFactual:
    """Responde perguntas ancoradas em fatos conhecidos do corpus."""

    def __init__(self, gerador: GeradorDeTexto, fatos: Iterable[FatoHistorico]):
        self._gerador = gerador
        self._fatos = tuple(fatos)

    def executar(self, pergunta: str) -> str:
        contexto = "\n".join(f"- {f.texto} (fonte: {f.fonte})" for f in self._fatos)
        prompt = f"Contexto:\n{contexto}\n\nPergunta: {pergunta}"
        return self._gerador.gerar(_INSTRUCAO_SISTEMA, prompt)
