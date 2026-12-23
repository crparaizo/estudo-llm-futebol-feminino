"""CLI: monta retriever + gerador, indexa o corpus e responde com RAG."""

from __future__ import annotations

import sys

from futebol_rag.application.responder_com_rag import ResponderComRAG
from futebol_rag.infrastructure.chroma_retriever import ChromaRetriever
from futebol_rag.infrastructure.config import ParametrosRAG
from futebol_rag.infrastructure.corpus_loader import FONTE_CORPUS, carregar_corpus_texto
from futebol_rag.infrastructure.ollama_gerador import OllamaGerador


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    pergunta = " ".join(argv) or "Quantos títulos da Copa América Feminina o Brasil tem?"

    params = ParametrosRAG()
    retriever = ChromaRetriever(params)
    retriever.indexar_texto(carregar_corpus_texto(), FONTE_CORPUS)

    caso_de_uso = ResponderComRAG(retriever, OllamaGerador(params), k=params.k)
    resultado = caso_de_uso.executar(pergunta)

    print(f"Pergunta: {pergunta}\n")
    print("Trecho(s) recuperado(s):")
    for i, trecho in enumerate(resultado.trechos, start=1):
        texto = trecho.texto.strip().replace("\n", " ")
        print(f"  [{i}] {texto[:160]}... (fonte: {trecho.fonte})")
    print(f"\nResposta: {resultado.resposta}")


if __name__ == "__main__":
    main()
