"""Adaptação do Tema 15 — LLM como juiz (LLM-as-judge).

Marcado como LENTO: usa o juiz qwen3:4b, cuja execução real pode levar mais de 15
minutos. A UI deve mostrar o aviso antes de executar. Só o modelo AVALIADO é
parametrizável (modelo, temperature); o JUIZ (qwen3:4b) é FIXO por design.
"""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.temas._base import caminhos, executor_parametrizado

PASTA = "15-llm-as-judge"

# Só o modelo avaliado é parametrizável; o juiz permanece fixo.
CAMPOS = ["modelo", "temperature"]


def construir() -> Tema:
    md, py = caminhos(PASTA)
    return Tema(
        id="15",
        titulo="LLM como juiz (LLM-as-judge)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="import",
        executor=executor_parametrizado(PASTA, "main", CAMPOS),
        parametros_configuraveis=list(CAMPOS),
        lento=True,
        aviso=(
            "Execução LENTA: o juiz qwen3:4b pode levar mais de 15 minutos e exige "
            "os modelos qwen3:0.6b e qwen3:4b baixados no Ollama. Os parâmetros "
            "ajustam só o modelo avaliado; o juiz é fixo."
        ),
    )
