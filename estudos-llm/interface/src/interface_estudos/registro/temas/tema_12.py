"""Adaptação do Tema 12 — BFA (Backend for Agents).

Estratégia HTTP: o tema 12 expõe ``app = FastAPI()`` com POST /perguntar e
GET /selecoes. Subimos o backend num subprocesso uvicorn e falamos com ele por
HTTP, como um cliente real faria. Os parâmetros ``modelo`` e ``temperature`` da
UI são propagados no CORPO (json) da chamada POST /perguntar, que agora aceita
esses campos opcionais no ``PerguntaIn`` do tema.
"""

from __future__ import annotations

from interface_estudos.dominio.parametros import ParametrosLLM
from interface_estudos.dominio.tema import Tema
from interface_estudos.execucao.executor_http import executar_http_bfa
from interface_estudos.execucao.resultado import ResultadoExecucao
from interface_estudos.registro.temas._base import caminhos, dir_tema

PASTA = "12-bfa"


def construir() -> Tema:
    md, py = caminhos(PASTA)
    base = dir_tema(PASTA)

    def _executar(params: ParametrosLLM) -> ResultadoExecucao:
        chamadas = [
            {"metodo": "GET", "rota": "/selecoes"},
            {
                "metodo": "POST",
                "rota": "/perguntar",
                "json": {
                    "pergunta": "Quantos títulos a Alemanha tem?",
                    "modelo": params.modelo,
                    "temperature": params.temperature,
                },
            },
        ]
        return executar_http_bfa(base, chamadas)

    return Tema(
        id="12",
        titulo="BFA (Backend for Agents)",
        caminho_resumo_md=md,
        caminho_resumo_py=py,
        estrategia="http",
        # Propagados pelo corpo HTTP ao endpoint /perguntar.
        executor=_executar,
        parametros_configuraveis=["modelo", "temperature"],
    )
