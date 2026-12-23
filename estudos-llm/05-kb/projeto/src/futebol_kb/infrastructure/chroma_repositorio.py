"""Adapter da port `RepositorioDeConhecimento` usando chromadb + OllamaEmbeddings.

Único módulo do projeto que importa chromadb/langchain. O chunking, os embeddings e a
persistência vivem todos aqui, atrás da port. O domínio não sabe que existe Chroma.
"""

from __future__ import annotations

from collections.abc import Iterable

from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document as LCDocument
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from futebol_kb.domain.entidades import Documento, TrechoRecuperado
from futebol_kb.infrastructure.config import ParametrosKB


class ChromaRepositorioDeConhecimento:
    """Implementa `RepositorioDeConhecimento` com Chroma persistente e nomic-embed-text."""

    def __init__(self, params: ParametrosKB | None = None):
        self._params = params or ParametrosKB()
        self._splitter = RecursiveCharacterTextSplitter(
            chunk_size=self._params.chunk_size,
            chunk_overlap=self._params.chunk_overlap,
        )
        self._embeddings = OllamaEmbeddings(model=self._params.modelo_embeddings)
        self._store = Chroma(
            collection_name=self._params.nome_colecao,
            embedding_function=self._embeddings,
            persist_directory=self._params.diretorio_persistencia,
        )

    def indexar(self, documentos: Iterable[Documento]) -> None:
        # Divide cada documento em chunks, preservando a fonte nos metadados.
        lc_docs: list[LCDocument] = []
        for doc in documentos:
            for chunk in self._splitter.split_text(doc.texto):
                lc_docs.append(LCDocument(page_content=chunk, metadata={"fonte": doc.fonte}))
        if lc_docs:
            self._store.add_documents(lc_docs)

    def buscar(self, consulta: str, k: int = 2) -> list[TrechoRecuperado]:
        encontrados = self._store.similarity_search(consulta, k=k)
        return [
            TrechoRecuperado(
                texto=doc.page_content,
                fonte=str(doc.metadata.get("fonte", "desconhecida")),
            )
            for doc in encontrados
        ]
