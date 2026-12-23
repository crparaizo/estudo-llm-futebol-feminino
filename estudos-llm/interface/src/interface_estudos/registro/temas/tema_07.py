"""Adaptação do Tema 07 — MCP (Model Context Protocol).

Estratégia SUBPROCESSO: o ``resumo.py`` do tema 07 é cliente e servidor ao mesmo
tempo e já auto-spawna o servidor via stdio usando ``sys.executable``. Rodá-lo
como script (e não por import) respeita esse desenho de transporte stdio.
"""

from __future__ import annotations

from interface_estudos.dominio.tema import Tema
from interface_estudos.execucao.executor_subprocesso import executar_subprocesso
from interface_estudos.execucao.resultado import ResultadoExecucao
from interface_estudos.dominio.parametros import ParametrosLLM
from interface_estudos.registro.temas._base import caminhos, dir_tema

PASTA = "07-mcp"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    base = dir_tema(PASTA)

    def _executar(_params: ParametrosLLM) -> ResultadoExecucao:
        return executar_subprocesso(base)

    return Tema(
        id="07",
        titulo="MCP (Model Context Protocol)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="subprocesso",
        executor=_executar,
        # Não chama o Ollama (só o SDK mcp): sem parâmetros de geração.
        parametros_configuraveis=[],
        usa_ollama=False,
    )
