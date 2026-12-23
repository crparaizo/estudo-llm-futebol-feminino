"""Resumo executável — Tema 06: RAG (Retrieval-Augmented Generation).

RAG = recuperar + aumentar + gerar. Em vez de confiar na memória do modelo, buscamos os
trechos relevantes na KB (tema 05) e os entregamos como CONTEXTO no prompt. O modelo
responde a partir desse contexto e cita o trecho recuperado.

    RETRIEVE  ->  AUGMENT            ->  GENERATE
    (busca na    (injeta os trechos      (ChatOllama responde
     KB/Chroma)   no prompt)              usando SÓ o contexto)

Este tema reutiliza a KB/padrão de retrieval do tema 05.

Pré-requisitos: `ollama serve` ativo e os modelos qwen3:0.6b e nomic-embed-text baixados.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from pathlib import Path

from langchain_community.vectorstores import Chroma
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

MODELO_CHAT = "qwen3:0.6b"
MODELO_EMBEDDINGS = "nomic-embed-text"

CORPUS = (
    Path(__file__).resolve().parents[1]
    / "shared"
    / "corpus"
    / "futebol_feminino.md"
)
DIR_PERSISTENCIA = Path(__file__).resolve().parent / ".chroma"


def construir_retriever() -> object:
    """Indexa o corpus no Chroma (como no tema 05) e devolve um retriever."""
    texto = CORPUS.read_text(encoding="utf-8")
    chunks = RecursiveCharacterTextSplitter(
        chunk_size=700, chunk_overlap=120
    ).split_text(texto)

    store = Chroma.from_texts(
        texts=chunks,
        embedding=OllamaEmbeddings(model=MODELO_EMBEDDINGS),
        persist_directory=str(DIR_PERSISTENCIA),
        collection_name="futebol_feminino",
    )
    return store.as_retriever(search_kwargs={"k": 2})


def formatar_contexto(documentos: list) -> str:
    """AUGMENT: junta os trechos recuperados num bloco de contexto."""
    return "\n\n".join(doc.page_content.strip() for doc in documentos)


def _construir_llm(overrides: dict | None = None) -> ChatOllama:
    """Monta o ChatOllama do RAG; ``overrides`` sobrescreve os defaults.

    ``None`` preserva os defaults do tema. Chaves aceitas: ``modelo`` (vira
    ``model``), ``temperature``, ``top_p`` e ``num_ctx``. Os embeddings
    (nomic-embed-text) não são parametrizados.
    """
    kwargs = {
        "model": MODELO_CHAT,
        "temperature": 0.2,
        "top_p": 0.9,
        "num_ctx": 2048,
        "seed": 42,
    }
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    return ChatOllama(**kwargs)


def main(overrides: dict | None = None) -> None:
    retriever = construir_retriever()

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Você responde em português do Brasil, de forma curta e factual, usando "
                "SOMENTE o contexto. Se não estiver no contexto, diga que não sabe.",
            ),
            ("human", "Contexto:\n{contexto}\n\nPergunta: {pergunta}"),
        ]
    )
    llm = _construir_llm(overrides)
    parser = StrOutputParser()

    pergunta = "Quantos títulos da Copa América Feminina o Brasil tem?"

    # RETRIEVE
    recuperados = retriever.invoke(pergunta)
    contexto = formatar_contexto(recuperados)

    # GENERATE (com o contexto aumentado)
    resposta = (prompt | llm | parser).invoke(
        {"contexto": contexto, "pergunta": pergunta}
    )

    print(f"Pergunta: {pergunta}\n")
    print("Trecho(s) recuperado(s):")
    for i, doc in enumerate(recuperados, start=1):
        trecho = doc.page_content.strip().replace("\n", " ")
        print(f"  [{i}] {trecho[:160]}...")
    print(f"\nResposta: {resposta}")


if __name__ == "__main__":
    main()
