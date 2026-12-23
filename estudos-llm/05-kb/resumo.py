"""Resumo executável — Tema 05: base de conhecimento (KB) com embeddings.

Uma KB (base de conhecimento) transforma documentos em texto num índice pesquisável
por SIGNIFICADO, não por palavra exata. O caminho é sempre o mesmo:

    1. CARREGAR o documento (aqui, o corpus de futebol feminino);
    2. DIVIDIR em pedaços (chunks) com `RecursiveCharacterTextSplitter`;
    3. GERAR embeddings de cada chunk com `OllamaEmbeddings(model='nomic-embed-text')`;
    4. PERSISTIR os vetores no vector store (chromadb, local);
    5. BUSCAR por similaridade: a pergunta vira embedding e o store devolve os
       chunks mais parecidos.

Esta KB é a base reutilizada pelo RAG do tema 06.

Pré-requisitos: `ollama serve` ativo e o modelo nomic-embed-text baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from pathlib import Path

from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Modelo de embeddings local (gera os vetores). NÃO é um modelo de chat.
MODELO_EMBEDDINGS = "nomic-embed-text"

# Fonte dos fatos: o corpus único e versionado do repositório.
CORPUS = (
    Path(__file__).resolve().parents[1]
    / "shared"
    / "corpus"
    / "futebol_feminino.md"
)

# Diretório de persistência do Chroma. Fica sob uma pasta ignorada pelo git
# (.chroma/ está no .gitignore do tema).
DIR_PERSISTENCIA = Path(__file__).resolve().parent / ".chroma"


def construir_kb(overrides: dict | None = None) -> Chroma:
    """Carrega o corpus, divide em chunks, gera embeddings e persiste no Chroma.

    ``overrides=None`` usa o modelo de embeddings padrão. A única chave aceita é
    ``modelo`` (troca o modelo de embeddings); não há parâmetros de geração aqui
    (temperature/top_p não têm efeito em embeddings).
    """
    # 1. CARREGAR: lê o corpus em texto puro.
    texto = CORPUS.read_text(encoding="utf-8")

    # 2. DIVIDIR: chunk_size é o tamanho-alvo de cada pedaço (em caracteres) e
    #    chunk_overlap repete um trecho entre pedaços vizinhos para não cortar o
    #    contexto no meio de uma frase. Ajuste e compare a qualidade da busca.
    splitter = RecursiveCharacterTextSplitter(chunk_size=700, chunk_overlap=120)
    chunks = splitter.split_text(texto)

    # 3+4. EMBEDDINGS + PERSISTÊNCIA: o Chroma gera o embedding de cada chunk com
    #      o modelo do Ollama e grava os vetores no diretório persistente.
    modelo = (overrides or {}).get("modelo", MODELO_EMBEDDINGS)
    embeddings = OllamaEmbeddings(model=modelo)
    return Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        persist_directory=str(DIR_PERSISTENCIA),
        collection_name="futebol_feminino",
    )


def main() -> None:
    kb = construir_kb()
    pergunta = "Quantos títulos da Copa América Feminina o Brasil tem?"

    # 5. BUSCAR: os k chunks mais parecidos com a pergunta.
    resultados = kb.similarity_search(pergunta, k=2)

    print(f"Pergunta: {pergunta}\n")
    print("Trechos recuperados da KB:")
    for i, doc in enumerate(resultados, start=1):
        trecho = doc.page_content.strip().replace("\n", " ")
        print(f"  [{i}] {trecho[:200]}...")


if __name__ == "__main__":
    main()
