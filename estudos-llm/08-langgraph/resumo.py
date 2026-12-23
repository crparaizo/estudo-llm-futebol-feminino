"""Resumo executável — Tema 08: LangGraph (grafos de estado).

LangGraph modela um fluxo de LLM como um GRAFO: um `StateGraph` onde o estado é
um dicionário tipado (`TypedDict`), os NÓS são funções que leem/atualizam o
estado e as ARESTAS ligam os nós. Uma aresta CONDICIONAL roteia para nós
diferentes conforme o estado atual.

Aqui montamos um fluxo de perguntas sobre seleções de futebol feminino:
  1. nó `classificar` decide se a pergunta é sobre "titulos" ou "jogadora";
  2. aresta condicional roteia para o nó especializado;
  3. o nó especializado chama o LLM com um contexto do corpus e escreve a resposta.

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from typing import TypedDict

from langchain_ollama import ChatOllama
from langgraph.graph import END, START, StateGraph

MODELO = "qwen3:0.6b"

# Contexto factual do corpus (shared/corpus/futebol_feminino.md).
# Fonte: FIFA Women's World Cup / Marta (footballer) — Wikipedia.
_CONTEXTO_TITULOS = (
    "EUA têm 4 títulos de Copa do Mundo (1991, 1999, 2015, 2019); Alemanha 2 (2003, 2007); "
    "Japão 1 (2011); Noruega 1 (1995); Espanha 1 (2023). O Brasil nunca venceu; melhor "
    "campanha foi o vice em 2007."
)
_CONTEXTO_JOGADORA = (
    "Marta é a maior artilheira da história das Copas do Mundo com 17 gols e foi eleita a "
    "melhor do mundo pela FIFA seis vezes. Formiga disputou seis Copas, recorde ao lado de "
    "Homare Sawa (Japão)."
)


class EstadoDaConversa(TypedDict):
    """Estado que flui pelo grafo: pergunta, rótulo e resposta final."""

    pergunta: str
    categoria: str
    resposta: str


def _llm(overrides: dict | None = None) -> ChatOllama:
    # temperature=0 e seed fixa deixam o fluxo didático reprodutível.
    # ``overrides=None`` preserva os defaults; chaves aceitas: modelo, temperature.
    kwargs = {"model": MODELO, "temperature": 0.0, "seed": 42}
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    return ChatOllama(**kwargs)


def classificar(estado: EstadoDaConversa) -> EstadoDaConversa:
    """Nó: rotula a pergunta como 'titulos' ou 'jogadora' (heurística simples)."""
    pergunta = estado["pergunta"].lower()
    if any(p in pergunta for p in ("jogadora", "marta", "artilheira", "formiga")):
        categoria = "jogadora"
    else:
        categoria = "titulos"
    return {"categoria": categoria}


def responder_titulos(
    estado: EstadoDaConversa, overrides: dict | None = None
) -> EstadoDaConversa:
    """Nó: responde sobre títulos, ancorado no contexto de títulos."""
    prompt = (
        f"Contexto: {_CONTEXTO_TITULOS}\n\n"
        f"Responda em uma frase: {estado['pergunta']}"
    )
    resposta = _llm(overrides).invoke(prompt).content
    return {"resposta": resposta}


def responder_jogadora(
    estado: EstadoDaConversa, overrides: dict | None = None
) -> EstadoDaConversa:
    """Nó: responde sobre jogadoras, ancorado no contexto de jogadoras."""
    prompt = (
        f"Contexto: {_CONTEXTO_JOGADORA}\n\n"
        f"Responda em uma frase: {estado['pergunta']}"
    )
    resposta = _llm(overrides).invoke(prompt).content
    return {"resposta": resposta}


def rotear(estado: EstadoDaConversa) -> str:
    """Função da aresta condicional: devolve o nome do próximo nó."""
    return estado["categoria"]


def montar_grafo(overrides: dict | None = None):
    """Monta o StateGraph com nós, aresta condicional e compila.

    ``overrides=None`` preserva os defaults; quando for um dict, os nós que chamam
    o LLM recebem os mesmos ``overrides`` (modelo, temperature).
    """
    grafo = StateGraph(EstadoDaConversa)
    grafo.add_node("classificar", classificar)
    grafo.add_node("titulos", lambda estado: responder_titulos(estado, overrides))
    grafo.add_node("jogadora", lambda estado: responder_jogadora(estado, overrides))

    grafo.add_edge(START, "classificar")
    grafo.add_conditional_edges(
        "classificar",
        rotear,
        {"titulos": "titulos", "jogadora": "jogadora"},
    )
    grafo.add_edge("titulos", END)
    grafo.add_edge("jogadora", END)
    return grafo.compile()


def main(overrides: dict | None = None) -> None:
    app = montar_grafo(overrides)
    for pergunta in (
        "Quantos títulos de Copa do Mundo a Espanha tem?",
        "Quem é a maior artilheira das Copas?",
    ):
        estado_final = app.invoke({"pergunta": pergunta})
        print(f"[{estado_final['categoria']}] {pergunta}")
        print(f"  -> {estado_final['resposta']}\n")


if __name__ == "__main__":
    main()
