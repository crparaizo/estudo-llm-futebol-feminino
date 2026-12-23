"""Resumo executável — Tema 11: skills (capacidades plugáveis).

Uma SKILL é uma capacidade autocontida: nome + descrição + schema de entrada +
prompt próprio. Registramos as skills num REGISTRO e um DESPACHANTE escolhe qual
executar (aqui, por nome), validando os parâmetros pelo schema antes de rodar.

Skills do exemplo (domínio: futebol feminino):
  - 'comparar_selecoes'   — compara títulos de duas seleções;
  - 'resumir_campanha'    — resume a campanha de uma seleção numa Copa.

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from typing import Protocol

from langchain_ollama import ChatOllama
from pydantic import BaseModel, ValidationError

MODELO = "qwen3:0.6b"

# Contexto factual do corpus (shared/corpus/futebol_feminino.md).
# Fonte: FIFA Women's World Cup — Wikipedia.
_CONTEXTO = (
    "Títulos de Copa do Mundo feminina: EUA 4 (1991, 1999, 2015, 2019); Alemanha 2 "
    "(2003, 2007); Japão 1 (2011); Noruega 1 (1995); Espanha 1 (2023). Brasil: nenhum, "
    "vice em 2007. Brasil é recordista da Copa América Feminina com 9 títulos."
)


def _llm(overrides: dict | None = None) -> ChatOllama:
    # ``overrides=None`` preserva os defaults; chaves aceitas: modelo, temperature.
    kwargs = {"model": MODELO, "temperature": 0.2, "seed": 42}
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    return ChatOllama(**kwargs)


class EntradaComparar(BaseModel):
    """Schema da skill de comparação."""

    selecao_a: str
    selecao_b: str


class EntradaResumir(BaseModel):
    """Schema da skill de resumo."""

    selecao: str
    ano: int


class Skill(Protocol):
    """Capacidade plugável: nome, schema e execução."""

    nome: str
    descricao: str

    def executar(self, argumentos: dict, overrides: dict | None = None) -> str:
        ...


class CompararSelecoes:
    nome = "comparar_selecoes"
    descricao = "Compara os títulos de Copa do Mundo de duas seleções."

    def executar(self, argumentos: dict, overrides: dict | None = None) -> str:
        e = EntradaComparar(**argumentos)
        prompt = (
            f"Contexto: {_CONTEXTO}\n\n"
            f"Compare, em uma frase, {e.selecao_a} e {e.selecao_b} em títulos de Copa."
        )
        return _llm(overrides).invoke(prompt).content


class ResumirCampanha:
    nome = "resumir_campanha"
    descricao = "Resume a campanha de uma seleção em uma Copa do Mundo."

    def executar(self, argumentos: dict, overrides: dict | None = None) -> str:
        e = EntradaResumir(**argumentos)
        prompt = (
            f"Contexto: {_CONTEXTO}\n\n"
            f"Resuma em uma frase a campanha da seleção {e.selecao} na Copa de {e.ano}."
        )
        return _llm(overrides).invoke(prompt).content


class RegistroDeSkills:
    """Catálogo de skills, consultável por nome."""

    def __init__(self) -> None:
        self._skills: dict[str, Skill] = {}

    def registrar(self, skill: Skill) -> None:
        self._skills[skill.nome] = skill

    def obter(self, nome: str) -> Skill:
        if nome not in self._skills:
            raise KeyError(f"Skill '{nome}' não registrada. Disponíveis: {list(self._skills)}")
        return self._skills[nome]


def despachar(
    registro: RegistroDeSkills,
    nome: str,
    argumentos: dict,
    overrides: dict | None = None,
) -> str:
    """Despacho por nome: localiza a skill e a executa (o schema valida a entrada).

    ``overrides=None`` preserva os defaults; quando for um dict, é repassado à
    skill (modelo, temperature).
    """
    try:
        return registro.obter(nome).executar(argumentos, overrides)
    except ValidationError as erro:
        return f"Argumentos inválidos para '{nome}': {erro}"


def main(overrides: dict | None = None) -> None:
    registro = RegistroDeSkills()
    registro.registrar(CompararSelecoes())
    registro.registrar(ResumirCampanha())

    print(
        despachar(
            registro,
            "comparar_selecoes",
            {"selecao_a": "EUA", "selecao_b": "Brasil"},
            overrides,
        )
    )
    print(
        despachar(
            registro, "resumir_campanha", {"selecao": "Brasil", "ano": 2007}, overrides
        )
    )


if __name__ == "__main__":
    main()
