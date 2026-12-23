"""Carrega o corpus compartilhado (fonte única e versionada do repositório)."""

from __future__ import annotations

from pathlib import Path

# .../06-rag/projeto/src/futebol_rag/infrastructure/corpus_loader.py -> estudos-llm/
_RAIZ_ENTREGA = Path(__file__).resolve().parents[5]
CORPUS = _RAIZ_ENTREGA / "shared" / "corpus" / "futebol_feminino.md"

FONTE_CORPUS = "shared/corpus/futebol_feminino.md"


def carregar_corpus_texto() -> str:
    """Lê o corpus em disco e devolve o texto completo."""
    return CORPUS.read_text(encoding="utf-8")
