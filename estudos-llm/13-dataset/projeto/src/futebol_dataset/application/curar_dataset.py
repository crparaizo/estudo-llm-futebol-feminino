"""Caso de uso: curar e persistir o dataset de avaliação.

Recebe os exemplos já construídos, valida o mínimo de negócio (não pode estar vazio)
e delega a persistência à port `RepositorioDeDataset`.
"""

from __future__ import annotations

from futebol_dataset.domain.entidades import ExemploDeAvaliacao
from futebol_dataset.domain.ports import RepositorioDeDataset


class CurarDataset:
    """Salva o dataset e o relê para confirmar que carrega e valida."""

    def __init__(self, repositorio: RepositorioDeDataset):
        self._repositorio = repositorio

    def executar(self, exemplos: list[ExemploDeAvaliacao]) -> list[ExemploDeAvaliacao]:
        if not exemplos:
            raise ValueError("O dataset de avaliação não pode ser vazio.")
        self._repositorio.salvar(exemplos)
        return self._repositorio.carregar()
