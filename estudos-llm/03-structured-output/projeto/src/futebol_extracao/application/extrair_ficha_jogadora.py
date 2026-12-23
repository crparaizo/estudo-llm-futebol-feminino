"""Caso de uso: extrair a ficha de uma jogadora de um texto."""

from __future__ import annotations

from futebol_extracao.domain.modelos import FichaJogadora
from futebol_extracao.domain.ports import ExtratorDeFicha


class ExtrairFichaJogadora:
    """Delega a extração ao adapter (port `ExtratorDeFicha`)."""

    def __init__(self, extrator: ExtratorDeFicha):
        self._extrator = extrator

    def executar(self, texto: str) -> FichaJogadora:
        return self._extrator.extrair(texto)
