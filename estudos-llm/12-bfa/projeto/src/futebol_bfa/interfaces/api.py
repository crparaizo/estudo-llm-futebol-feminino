"""API FastAPI do BFA: rotas, modelos de request/response e injeção de dependências.

A rota `/perguntar` depende de um `ResponderPergunta` resolvido por `obter_caso_de_uso`.
Nos testes, sobrescrevemos essa dependência por um caso de uso com agente fake
(sem Ollama). Em produção, `criar_app` injeta o agente real.
"""

from __future__ import annotations

from fastapi import Depends, FastAPI
from pydantic import BaseModel

from futebol_bfa.application.responder_pergunta import ResponderPergunta
from futebol_bfa.infrastructure.repositorio_corpus import RepositorioCorpus


class PerguntaIn(BaseModel):
    """Corpo da requisição de POST /perguntar."""

    pergunta: str


class RespostaOut(BaseModel):
    """Corpo da resposta de POST /perguntar."""

    resposta: str


class SelecoesOut(BaseModel):
    """Corpo da resposta de GET /selecoes."""

    selecoes: list[str]


def obter_caso_de_uso() -> ResponderPergunta:
    """Dependência: o caso de uso padrão. Sobrescrita nos testes por um fake."""
    raise NotImplementedError(
        "Configure o caso de uso via criar_app() ou dependency_overrides nos testes."
    )


def criar_app(caso_de_uso: ResponderPergunta, repositorio: RepositorioCorpus) -> FastAPI:
    """Monta o app FastAPI injetando o caso de uso e o repositório."""
    app = FastAPI(title="BFA — Futebol Feminino")
    app.dependency_overrides[obter_caso_de_uso] = lambda: caso_de_uso

    @app.post("/perguntar", response_model=RespostaOut)
    def perguntar(
        entrada: PerguntaIn,
        caso: ResponderPergunta = Depends(obter_caso_de_uso),
    ) -> RespostaOut:
        return RespostaOut(resposta=caso.executar(entrada.pergunta))

    @app.get("/selecoes", response_model=SelecoesOut)
    def selecoes() -> SelecoesOut:
        return SelecoesOut(selecoes=repositorio.listar_nomes())

    return app
