"""Carrega alguns exemplos do dataset de avaliação (JSONL do tema 13)."""

from __future__ import annotations

import json
from pathlib import Path

# .../15-llm-as-judge/projeto/src/futebol_juiz/infrastructure/dataset_loader.py
#   -> estudos-llm/
_RAIZ_ENTREGA = Path(__file__).resolve().parents[5]
DATASET_JSONL = _RAIZ_ENTREGA / "13-dataset" / "data" / "avaliacao.jsonl"


def carregar_exemplos(limite: int = 3, caminho: Path | None = None) -> list[dict]:
    """Lê o JSONL e devolve até `limite` exemplos."""
    origem = caminho or DATASET_JSONL
    exemplos: list[dict] = []
    with origem.open(encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha:
                exemplos.append(json.loads(linha))
    return exemplos[:limite]
