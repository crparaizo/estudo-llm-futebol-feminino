"""Testes dos casos de uso com repositório FAKE (sem subir o servidor MCP)."""

from __future__ import annotations

from futebol_mcp.application.consultas import BuscarJogadora, PanoramaSelecoes
from futebol_mcp.domain.entidades import Jogadora


class RepositorioFake:
    """Satisfaz a port `RepositorioDeJogadoras` com dados fixos."""

    def __init__(self) -> None:
        self._jogadoras = {
            "marta": Jogadora(nome="Marta", resumo="Maior artilheira das Copas.", fonte="Wikipedia"),
        }

    def buscar(self, nome: str) -> Jogadora | None:
        return self._jogadoras.get(nome.strip().lower())

    def panorama_selecoes(self) -> str:
        return "Brasil: sede da Copa de 2027."


def test_buscar_jogadora_existente_inclui_fonte():
    caso = BuscarJogadora(RepositorioFake())

    saida = caso.executar("Marta")

    assert "Maior artilheira das Copas." in saida
    assert "Wikipedia" in saida


def test_buscar_jogadora_inexistente():
    caso = BuscarJogadora(RepositorioFake())

    assert "Sem dados" in caso.executar("Fulana")


def test_panorama_selecoes():
    caso = PanoramaSelecoes(RepositorioFake())

    assert "Brasil" in caso.executar()
