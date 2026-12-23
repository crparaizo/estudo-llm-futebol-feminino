"""Caso de uso: o grafo de estado do fluxo de perguntas.

Os nós são funções `estado -> estado_parcial` que operam sobre a port
`ModeloDeTexto`. Montamos o `StateGraph` do LangGraph aqui (application), mas o
LangGraph é só orquestração: a lógica de futebol e a chamada ao LLM passam pela
port do domínio, então o grafo é testável com um modelo fake.
"""

from __future__ import annotations

from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from futebol_langgraph.domain.corpus import CONTEXTO_JOGADORA, CONTEXTO_TITULOS
from futebol_langgraph.domain.ports import ModeloDeTexto


class EstadoDaConversa(TypedDict):
    """Estado que flui pelo grafo."""

    pergunta: str
    categoria: str
    resposta: str


def _classificar(estado: EstadoDaConversa) -> EstadoDaConversa:
    """Nó: rotula a pergunta como 'titulos' ou 'jogadora'."""
    pergunta = estado["pergunta"].lower()
    if any(p in pergunta for p in ("jogadora", "marta", "artilheira", "formiga")):
        return {"categoria": "jogadora"}
    return {"categoria": "titulos"}


def _rotear(estado: EstadoDaConversa) -> str:
    """Função da aresta condicional: devolve o nome do próximo nó."""
    return estado["categoria"]


def montar_grafo(modelo: ModeloDeTexto):
    """Monta e compila o StateGraph, injetando o modelo nos nós de resposta."""

    def responder_titulos(estado: EstadoDaConversa) -> EstadoDaConversa:
        prompt = f"Contexto: {CONTEXTO_TITULOS}\n\nResponda em uma frase: {estado['pergunta']}"
        return {"resposta": modelo.responder(prompt)}

    def responder_jogadora(estado: EstadoDaConversa) -> EstadoDaConversa:
        prompt = f"Contexto: {CONTEXTO_JOGADORA}\n\nResponda em uma frase: {estado['pergunta']}"
        return {"resposta": modelo.responder(prompt)}

    grafo = StateGraph(EstadoDaConversa)
    grafo.add_node("classificar", _classificar)
    grafo.add_node("titulos", responder_titulos)
    grafo.add_node("jogadora", responder_jogadora)

    grafo.add_edge(START, "classificar")
    grafo.add_conditional_edges(
        "classificar",
        _rotear,
        {"titulos": "titulos", "jogadora": "jogadora"},
    )
    grafo.add_edge("titulos", END)
    grafo.add_edge("jogadora", END)
    return grafo.compile()
