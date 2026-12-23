"""Carrega o dataset de avaliação (JSONL do tema 13), linha a linha."""

from __future__ import annotations

import json
from pathlib import Path

# .../14-evaluation/projeto/src/futebol_avaliacao/infrastructure/dataset_loader.py
#   -> estudos-llm/
_RAIZ_ENTREGA = Path(__file__).resolve().parents[5]
DATASET_JSONL = _RAIZ_ENTREGA / "13-dataset" / "data" / "avaliacao.jsonl"


def carregar_dataset(caminho: Path | None = None) -> list[dict]:
    """Lê o JSONL (um objeto por linha) e devolve a lista de exemplos."""
    origem = caminho or DATASET_JSONL
    exemplos: list[dict] = []
    with origem.open(encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha:
                exemplos.append(json.loads(linha))
    return exemplos
