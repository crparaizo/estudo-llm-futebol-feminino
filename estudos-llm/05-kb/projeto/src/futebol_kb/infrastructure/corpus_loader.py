"""Carrega o corpus compartilhado como documentos do domínio.

O corpus vive em estudos-llm/shared/corpus/futebol_feminino.md (fonte única e versionada).
"""

from __future__ import annotations

from pathlib import Path

from futebol_kb.domain.entidades import Documento

# .../05-kb/projeto/src/futebol_kb/infrastructure/corpus_loader.py -> sobe até estudos-llm/
_RAIZ_ENTREGA = Path(__file__).resolve().parents[5]
CORPUS = _RAIZ_ENTREGA / "shared" / "corpus" / "futebol_feminino.md"

FONTE_CORPUS = "shared/corpus/futebol_feminino.md"


def carregar_corpus() -> list[Documento]:
    """Lê o corpus em disco e devolve um único documento com o texto completo."""
    texto = CORPUS.read_text(encoding="utf-8")
    return [Documento(texto=texto, fonte=FONTE_CORPUS)]
