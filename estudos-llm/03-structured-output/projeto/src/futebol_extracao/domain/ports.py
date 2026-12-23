"""Ports do domínio."""

from __future__ import annotations

from typing import Protocol

from futebol_extracao.domain.modelos import FichaJogadora


class ExtratorDeFicha(Protocol):
    """Extrai uma `FichaJogadora` a partir de um texto livre."""

    def extrair(self, texto: str) -> FichaJogadora:
        ...
