"""CLI: registra as skills e despacha dois pedidos de exemplo."""

from __future__ import annotations

from futebol_skills.application.registro import Despachante, RegistroDeSkills
from futebol_skills.application.skills_futebol import CompararSelecoes, ResumirCampanha
from futebol_skills.infrastructure.config import ParametrosLLM
from futebol_skills.infrastructure.ollama_modelo_adapter import OllamaModeloAdapter


def main() -> None:
    modelo = OllamaModeloAdapter(ParametrosLLM())

    registro = RegistroDeSkills()
    registro.registrar(CompararSelecoes(modelo))
    registro.registrar(ResumirCampanha(modelo))
    despachante = Despachante(registro)

    print("Skills registradas:", registro.listar())
    print(despachante.despachar("comparar_selecoes", {"selecao_a": "EUA", "selecao_b": "Brasil"}))
    print(despachante.despachar("resumir_campanha", {"selecao": "Brasil", "ano": 2007}))


if __name__ == "__main__":
    main()
