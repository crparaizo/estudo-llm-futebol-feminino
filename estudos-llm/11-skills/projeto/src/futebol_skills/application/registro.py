"""Caso de uso: registro e despacho de skills.

O `RegistroDeSkills` é o catálogo plugável; o `Despachante` escolhe a skill por
nome e a executa. Ambos dependem só da port `Skill`, então aceitam qualquer skill
concreta (inclusive fakes nos testes).
"""

from __future__ import annotations

from futebol_skills.domain.ports import Skill


class RegistroDeSkills:
    """Catálogo de skills consultável por nome."""

    def __init__(self) -> None:
        self._skills: dict[str, Skill] = {}

    def registrar(self, skill: Skill) -> None:
        self._skills[skill.nome] = skill

    def obter(self, nome: str) -> Skill:
        if nome not in self._skills:
            disponiveis = list(self._skills)
            raise KeyError(f"Skill '{nome}' não registrada. Disponíveis: {disponiveis}")
        return self._skills[nome]

    def listar(self) -> list[tuple[str, str]]:
        """Devolve (nome, descrição) de cada skill, útil para descoberta/documentação."""
        return [(s.nome, s.descricao) for s in self._skills.values()]


class Despachante:
    """Despacha um pedido por nome para a skill correspondente."""

    def __init__(self, registro: RegistroDeSkills):
        self._registro = registro

    def despachar(self, nome: str, argumentos: dict) -> str:
        return self._registro.obter(nome).executar(argumentos)
