"""Resumo executável — Tema 09: memória de conversa.

Um LLM não lembra de nada entre chamadas: cada `invoke` é independente. A
MEMÓRIA é o que carregamos de volta para dentro do prompt a cada turno.

Aqui combinamos dois mecanismos do LangGraph:
  - um `StateGraph` cujo estado acumula a lista de mensagens;
  - um `MemorySaver` (checkpointer) que PERSISTE o estado por `thread_id`, de modo
    que turnos diferentes da mesma conversa continuam de onde pararam.

Aplicamos ainda uma JANELA de mensagens: mandamos ao LLM só as últimas N, para o
contexto não crescer sem limite.

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from typing import Annotated, TypedDict

from langchain_core.messages import AIMessage, BaseMessage, HumanMessage
from langchain_ollama import ChatOllama
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages

MODELO = "qwen3:0.6b"
JANELA = 6  # nº máximo de mensagens enviadas ao LLM por turno (janela deslizante).


class EstadoDaConversa(TypedDict):
    """O estado acumula mensagens; `add_messages` ANEXA em vez de sobrescrever."""

    mensagens: Annotated[list[BaseMessage], add_messages]


def _llm(overrides: dict | None = None) -> ChatOllama:
    # ``overrides=None`` preserva os defaults; chaves aceitas: modelo, temperature.
    kwargs = {"model": MODELO, "temperature": 0.3, "seed": 42}
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    return ChatOllama(**kwargs)


def responder(
    estado: EstadoDaConversa, overrides: dict | None = None
) -> EstadoDaConversa:
    """Nó: responde usando apenas as últimas `JANELA` mensagens (janela deslizante)."""
    janela = estado["mensagens"][-JANELA:]
    resposta = _llm(overrides).invoke(janela)
    return {"mensagens": [AIMessage(resposta.content)]}


def montar_app(overrides: dict | None = None):
    """Grafo de um nó + checkpointer em memória para manter estado entre turnos.

    ``overrides=None`` preserva os defaults; quando for um dict, o nó que chama o
    LLM recebe os mesmos ``overrides`` (modelo, temperature).
    """
    grafo = StateGraph(EstadoDaConversa)
    grafo.add_node("responder", lambda estado: responder(estado, overrides))
    grafo.add_edge(START, "responder")
    grafo.add_edge("responder", END)
    return grafo.compile(checkpointer=MemorySaver())


def main(overrides: dict | None = None) -> None:
    app = montar_app(overrides)
    # O thread_id identifica a conversa; o checkpointer guarda o estado dela.
    config = {"configurable": {"thread_id": "conversa-futebol"}}

    for pergunta in (
        "Quem é a maior artilheira das Copas do Mundo femininas?",
        "E quantos gols ela tem?",  # 'ela' só faz sentido com memória do turno anterior.
    ):
        estado = app.invoke({"mensagens": [HumanMessage(pergunta)]}, config)
        print(f"Você: {pergunta}")
        print(f"Bot:  {estado['mensagens'][-1].content}\n")


if __name__ == "__main__":
    main()
