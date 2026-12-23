"""Testes do caso de uso com extrator FAKE (sem Ollama)."""

from __future__ import annotations

from futebol_extracao.application.extrair_ficha_jogadora import ExtrairFichaJogadora
from futebol_extracao.domain.modelos import FichaJogadora


class ExtratorFake:
    """Satisfaz a port `ExtratorDeFicha` devolvendo uma ficha fixa."""

    def __init__(self, ficha: FichaJogadora) -> None:
        self._ficha = ficha
        self.ultimo_texto: str | None = None

    def extrair(self, texto: str) -> FichaJogadora:
        self.ultimo_texto = texto
        return self._ficha


def test_executar_devolve_ficha_validada():
    ficha = FichaJogadora(nome="Marta", selecao="Brasil", gols_copa=17)
    caso = ExtrairFichaJogadora(ExtratorFake(ficha))

    resultado = caso.executar("Marta, Brasil, 17 gols")

    assert resultado.nome == "Marta"
    assert resultado.selecao == "Brasil"
    assert resultado.gols_copa == 17
    assert isinstance(resultado.gols_copa, int)


def test_executar_repassa_o_texto_ao_extrator():
    fake = ExtratorFake(FichaJogadora(nome="X", selecao="Y", gols_copa=0))
    caso = ExtrairFichaJogadora(fake)

    caso.executar("texto de entrada")

    assert fake.ultimo_texto == "texto de entrada"
