"""Utilitários compartilhados pelos módulos de adaptação dos temas.

Resolve os caminhos dos arquivos de cada tema relativos à raiz de ``estudos-llm/``
e oferece atalhos para montar o executor por import.
"""

from __future__ import annotations

from pathlib import Path
from typing import Callable

from interface_estudos.dominio.parametros import ParametrosLLM
from interface_estudos.execucao.executor_import import (
    carregar_modulo_resumo,
    executar_import,
)
from interface_estudos.execucao.resultado import ResultadoExecucao

# Raiz de estudos-llm/ (pasta que contém os 16 temas e a pasta interface/).
RAIZ_ESTUDOS = Path(__file__).resolve().parents[5]

# Parâmetros que fazem sentido ajustar num tema que gera texto com o modelo padrão.
PARAMS_GERACAO = ["modelo", "temperature", "top_p", "num_ctx", "num_predict"]


def dir_tema(pasta: str) -> Path:
    """Caminho absoluto da pasta de um tema (ex.: ``"01-llm-ollama"``)."""
    return RAIZ_ESTUDOS / pasta


def caminhos(pasta: str) -> tuple[Path, Path]:
    """Devolve ``(resumo.md, resumo.py)`` da pasta do tema."""
    base = dir_tema(pasta)
    return base / "resumo.md", base / "resumo.py"


def executor_main(pasta: str) -> Callable[[ParametrosLLM], ResultadoExecucao]:
    """Monta um executor por import que chama ``main()`` do ``resumo.py`` do tema.

    Reusa as funções do tema sem duplicar lógica de LLM: ``main()`` é o ponto de
    entrada que já orquestra as funções nomeadas do próprio ``resumo.py``. Usado
    para temas SEM Ollama (07, 13) e como fallback.
    """
    _, resumo_py = caminhos(pasta)

    def _executar(_params: ParametrosLLM) -> ResultadoExecucao:
        def _rodar() -> None:
            modulo = carregar_modulo_resumo(resumo_py)
            modulo.main()

        return executar_import(_rodar)

    return _executar


def executor_parametrizado(
    pasta: str, nome_funcao: str, campos: list[str]
) -> Callable[[ParametrosLLM], ResultadoExecucao]:
    """Monta um executor por import que PROPAGA os ``ParametrosLLM`` da UI ao tema.

    Dentro do callable, carrega o ``resumo.py`` do tema, monta um dict de
    ``overrides`` a partir de ``campos`` (os parâmetros com efeito real naquele
    tema) e chama ``getattr(modulo, nome_funcao)(overrides=overrides)``. Mapeia o
    campo ``modelo`` do ``ParametrosLLM`` para a chave ``modelo`` do override (cada
    ``resumo.py`` a converte para o formato do seu cliente). Se ``campos`` estiver
    vazio, chama a função sem overrides (comportamento padrão do tema).
    """
    _, resumo_py = caminhos(pasta)

    def _executar(params: ParametrosLLM) -> ResultadoExecucao:
        overrides = {campo: getattr(params, campo) for campo in campos}

        def _rodar() -> None:
            modulo = carregar_modulo_resumo(resumo_py)
            getattr(modulo, nome_funcao)(overrides=overrides)

        return executar_import(_rodar)

    return _executar
