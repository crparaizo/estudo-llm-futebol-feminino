"""Casos de uso: consultar jogadoras e o panorama das seleções."""

from __future__ import annotations

from futebol_mcp.domain.ports import RepositorioDeJogadoras


class BuscarJogadora:
    """Busca o resumo factual de uma jogadora pelo nome."""

    def __init__(self, repositorio: RepositorioDeJogadoras):
        self._repositorio = repositorio

    def executar(self, nome: str) -> str:
        jogadora = self._repositorio.buscar(nome)
        if jogadora is None:
            return f"Sem dados sobre a jogadora '{nome}'."
        return f"{jogadora.resumo} (fonte: {jogadora.fonte})"


class PanoramaSelecoes:
    """Devolve o panorama das principais seleções."""

    def __init__(self, repositorio: RepositorioDeJogadoras):
        self._repositorio = repositorio

    def executar(self) -> str:
        return self._repositorio.panorama_selecoes()
