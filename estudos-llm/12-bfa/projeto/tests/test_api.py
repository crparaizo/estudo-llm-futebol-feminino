"""Testes da API do BFA com TestClient (httpx) e agente FAKE (sem Ollama)."""

from __future__ import annotations

from fastapi.testclient import TestClient

from futebol_bfa.application.responder_pergunta import ResponderPergunta
from futebol_bfa.infrastructure.repositorio_corpus import RepositorioCorpus
from futebol_bfa.interfaces.api import criar_app


class AgenteFake:
    """Devolve a pergunta recebida, para verificar que o contexto foi injetado."""

    def responder(self, pergunta: str) -> str:
        return f"[fake] {pergunta}"


def _client() -> TestClient:
    repositorio = RepositorioCorpus()
    caso = ResponderPergunta(agente=AgenteFake(), repositorio=repositorio)
    return TestClient(criar_app(caso, repositorio))


def test_post_perguntar_responde_200():
    resposta = _client().post("/perguntar", json={"pergunta": "Títulos da Espanha?"})

    assert resposta.status_code == 200
    corpo = resposta.json()
    assert "resposta" in corpo
    # O caso de uso injeta o contexto da seleção citada na pergunta.
    assert "Espanha" in corpo["resposta"]
    assert "1 título de Copa do Mundo (2023)" in corpo["resposta"]


def test_post_perguntar_valida_corpo():
    # Falta o campo 'pergunta' -> 422 (validação do Pydantic/FastAPI).
    resposta = _client().post("/perguntar", json={})

    assert resposta.status_code == 422


def test_get_selecoes_responde_200_com_lista():
    resposta = _client().get("/selecoes")

    assert resposta.status_code == 200
    selecoes = resposta.json()["selecoes"]
    assert "brasil" in selecoes
    assert "espanha" in selecoes
