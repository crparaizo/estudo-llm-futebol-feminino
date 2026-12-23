"""Skills concretas do domínio de futebol feminino.

Cada skill tem nome, descrição, um schema Pydantic de entrada e um prompt próprio.
A geração de texto passa pela port `ModeloDeTexto`, então a skill não conhece o
provider de LLM.

Fonte dos dados do contexto: shared/corpus/futebol_feminino.md
(FIFA Women's World Cup — Wikipedia).
"""

from __future__ import annotations

from pydantic import BaseModel

from futebol_skills.domain.ports import ModeloDeTexto

_CONTEXTO = (
    "Títulos de Copa do Mundo feminina: EUA 4 (1991, 1999, 2015, 2019); Alemanha 2 "
    "(2003, 2007); Japão 1 (2011); Noruega 1 (1995); Espanha 1 (2023). Brasil: nenhum, "
    "vice em 2007. Brasil é recordista da Copa América Feminina com 9 títulos."
)


class EntradaComparar(BaseModel):
    """Schema da skill de comparação."""

    selecao_a: str
    selecao_b: str


class EntradaResumir(BaseModel):
    """Schema da skill de resumo de campanha."""

    selecao: str
    ano: int


class CompararSelecoes:
    """Skill: compara os títulos de Copa de duas seleções."""

    nome = "comparar_selecoes"
    descricao = "Compara os títulos de Copa do Mundo de duas seleções."

    def __init__(self, modelo: ModeloDeTexto):
        self._modelo = modelo

    def executar(self, argumentos: dict) -> str:
        e = EntradaComparar(**argumentos)
        prompt = (
            f"Contexto: {_CONTEXTO}\n\n"
            f"Compare, em uma frase, {e.selecao_a} e {e.selecao_b} em títulos de Copa."
        )
        return self._modelo.responder(prompt)


class ResumirCampanha:
    """Skill: resume a campanha de uma seleção numa Copa do Mundo."""

    nome = "resumir_campanha"
    descricao = "Resume a campanha de uma seleção em uma Copa do Mundo."

    def __init__(self, modelo: ModeloDeTexto):
        self._modelo = modelo

    def executar(self, argumentos: dict) -> str:
        e = EntradaResumir(**argumentos)
        prompt = (
            f"Contexto: {_CONTEXTO}\n\n"
            f"Resuma em uma frase a campanha da seleção {e.selecao} na Copa de {e.ano}."
        )
        return self._modelo.responder(prompt)
