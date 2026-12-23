"""Registro central dos 16 temas, na ordem 01 -> 16."""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas import (
    tema_01,
    tema_02,
    tema_03,
    tema_04,
    tema_05,
    tema_06,
    tema_07,
    tema_08,
    tema_09,
    tema_10,
    tema_11,
    tema_12,
    tema_13,
    tema_14,
    tema_15,
    tema_16,
)

TEMAS: list[Tema] = [
    tema_01.construir(),
    tema_02.construir(),
    tema_03.construir(),
    tema_04.construir(),
    tema_05.construir(),
    tema_06.construir(),
    tema_07.construir(),
    tema_08.construir(),
    tema_09.construir(),
    tema_10.construir(),
    tema_11.construir(),
    tema_12.construir(),
    tema_13.construir(),
    tema_14.construir(),
    tema_15.construir(),
    tema_16.construir(),
]


def obter(id: str) -> Tema:
    """Devolve o tema pelo ``id`` (ex.: ``"07"``); lança ``KeyError`` se não houver."""
    for tema in TEMAS:
        if tema.id == id:
            return tema
    raise KeyError(f"Tema não encontrado: {id!r}")
