"""Ponto de entrada do servidor: monta o app com o agente real (ChatOllama).

Sobe com uvicorn:
    PYTHONPATH=src .venv/Scripts/uvicorn futebol_bfa.interfaces.app:app
"""

from __future__ import annotations

from futebol_bfa.application.responder_pergunta import ResponderPergunta
from futebol_bfa.infrastructure.config import ParametrosLLM
from futebol_bfa.infrastructure.ollama_agente_adapter import OllamaAgenteAdapter
from futebol_bfa.infrastructure.repositorio_corpus import RepositorioCorpus
from futebol_bfa.interfaces.api import criar_app

_repositorio = RepositorioCorpus()
_caso_de_uso = ResponderPergunta(
    agente=OllamaAgenteAdapter(ParametrosLLM()),
    repositorio=_repositorio,
)

app = criar_app(_caso_de_uso, _repositorio)


def main() -> None:
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)


if __name__ == "__main__":
    main()
