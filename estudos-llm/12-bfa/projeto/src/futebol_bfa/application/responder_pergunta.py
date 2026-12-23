"""Caso de uso: responder uma pergunta pelo agente.

Enriquece a pergunta com o contexto da seleção citada (se houver) e delega ao
agente. Depende só das ports, então roda com um agente fake nos testes.
"""

from __future__ import annotations

from futebol_bfa.domain.ports import Agente, RepositorioDeSelecoes


class ResponderPergunta:
    """Orquestra a resposta: busca contexto no repositório e chama o agente."""

    def __init__(self, agente: Agente, repositorio: RepositorioDeSelecoes):
        self._agente = agente
        self._repositorio = repositorio

    def executar(self, pergunta: str) -> str:
        nome = self._selecao_citada(pergunta)
        contexto = self._repositorio.contexto(nome) if nome else None
        if contexto:
            pergunta = f"Contexto: {contexto}\n\n{pergunta}"
        return self._agente.responder(pergunta)

    def _selecao_citada(self, pergunta: str) -> str | None:
        texto = pergunta.lower()
        return next((n for n in self._repositorio.listar_nomes() if n in texto), None)
