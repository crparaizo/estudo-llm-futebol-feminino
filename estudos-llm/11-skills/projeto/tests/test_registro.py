"""Testes de registro, despacho e validação de schema com modelo FAKE (sem Ollama)."""

from __future__ import annotations

import pytest
from pydantic import ValidationError

from futebol_skills.application.registro import Despachante, RegistroDeSkills
from futebol_skills.application.skills_futebol import CompararSelecoes, ResumirCampanha


class ModeloFake:
    """Devolve o próprio prompt, para inspecionar o que a skill montou."""

    def responder(self, prompt: str) -> str:
        return prompt


def _despachante() -> Despachante:
    modelo = ModeloFake()
    registro = RegistroDeSkills()
    registro.registrar(CompararSelecoes(modelo))
    registro.registrar(ResumirCampanha(modelo))
    return Despachante(registro)


def test_despacho_por_nome_executa_skill_certa():
    resposta = _despachante().despachar(
        "comparar_selecoes", {"selecao_a": "EUA", "selecao_b": "Brasil"}
    )

    assert "EUA" in resposta and "Brasil" in resposta


def test_skill_nao_registrada_levanta_keyerror():
    with pytest.raises(KeyError):
        _despachante().despachar("inexistente", {})


def test_schema_valida_entrada():
    # 'ano' precisa ser inteiro; string não numérica deve falhar na validação.
    with pytest.raises(ValidationError):
        _despachante().despachar("resumir_campanha", {"selecao": "Brasil", "ano": "abc"})


def test_registro_lista_skills_para_descoberta():
    nomes = [n for n, _ in _despachante()._registro.listar()]

    assert "comparar_selecoes" in nomes
    assert "resumir_campanha" in nomes
