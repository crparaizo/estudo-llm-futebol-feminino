"""Adapter da port `Retriever` usando Chroma + OllamaEmbeddings (padrão do tema 05).

Único lugar que importa chromadb/langchain para a etapa de retrieval. Indexa o corpus
no primeiro uso e expõe a busca por similaridade.
"""

from __future__ import annotations

from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from futebol_rag.domain.entidades import TrechoRecuperado
from futebol_rag.infrastructure.config import ParametrosRAG


class ChromaRetriever:
    """Implementa `Retriever` sobre um índice Chroma persistente."""

    def __init__(self, params: ParametrosRAG | None = None):
        self._params = params or ParametrosRAG()
        self._embeddings = OllamaEmbeddings(model=self._params.modelo_embeddings)
        self._store = Chroma(
            collection_name=self._params.nome_colecao,
            embedding_function=self._embeddings,
            persist_directory=self._params.diretorio_persistencia,
        )

    def indexar_texto(self, texto: str, fonte: str) -> None:
        """Divide o texto em chunks e os persiste no vector store."""
        chunks = RecursiveCharacterTextSplitter(
            chunk_size=self._params.chunk_size,
            chunk_overlap=self._params.chunk_overlap,
        ).split_text(texto)
        if chunks:
            self._store.add_texts(texts=chunks, metadatas=[{"fonte": fonte}] * len(chunks))

    def recuperar(self, pergunta: str, k: int = 2) -> list[TrechoRecuperado]:
        encontrados = self._store.similarity_search(pergunta, k=k)
        return [
            TrechoRecuperado(
                texto=doc.page_content,
                fonte=str(doc.metadata.get("fonte", "desconhecida")),
            )
            for doc in encontrados
        ]
