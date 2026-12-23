"""Resumo executável — Tema 12: BFA (Backend for Agents).

Um BFA é o BACKEND HTTP que expõe um agente de LLM. Aqui é um app FastAPI mínimo
com dois endpoints:
  - POST /perguntar  -> recebe {"pergunta": "..."}, chama o LLM, devolve JSON;
  - GET  /selecoes   -> lista as seleções do corpus (dados, sem LLM).

Isto NÃO é um padrão de agente (tema 10): é a camada de serviço que *expõe* um
agente. Entrada e saída são modelos Pydantic, que o FastAPI valida e serializa.

Executar (requer ollama serve + qwen3:0.6b):
    .venv/Scripts/python resumo.py        # sobe uvicorn em http://127.0.0.1:8000
    # ou: .venv/Scripts/uvicorn resumo:app --reload
"""

from __future__ import annotations

from fastapi import FastAPI
from langchain_ollama import ChatOllama
from pydantic import BaseModel

MODELO = "qwen3:0.6b"

# Dados do corpus (shared/corpus/futebol_feminino.md).
# Fonte: FIFA Women's World Cup — Wikipedia.
_SELECOES = {
    "estados unidos": "4 títulos de Copa do Mundo (1991, 1999, 2015, 2019).",
    "alemanha": "2 títulos de Copa do Mundo (2003, 2007).",
    "japão": "1 título de Copa do Mundo (2011).",
    "noruega": "1 título de Copa do Mundo (1995).",
    "espanha": "1 título de Copa do Mundo (2023).",
    "brasil": "Nenhum título mundial; vice em 2007. Recordista da Copa América (9 títulos).",
}


class PerguntaIn(BaseModel):
    """Corpo da requisição de /perguntar.

    ``modelo`` e ``temperature`` são opcionais: ``None`` preserva o comportamento
    padrão (modelo fixo, temperatura 0); quando informados, sobrescrevem.
    """

    pergunta: str
    modelo: str | None = None
    temperature: float | None = None


class RespostaOut(BaseModel):
    """Corpo da resposta de /perguntar."""

    resposta: str


app = FastAPI(title="BFA — Futebol Feminino")


def _selecao_citada(texto: str) -> str | None:
    t = texto.lower()
    return next((nome for nome in _SELECOES if nome in t), None)


@app.post("/perguntar", response_model=RespostaOut)
def perguntar(entrada: PerguntaIn) -> RespostaOut:
    """Chama o LLM com o contexto da seleção citada (se houver) e responde."""
    nome = _selecao_citada(entrada.pergunta)
    contexto = _SELECOES.get(nome, "") if nome else ""
    prompt = f"Contexto: {contexto}\n\nResponda em uma frase: {entrada.pergunta}"
    modelo = entrada.modelo or MODELO
    temperature = entrada.temperature if entrada.temperature is not None else 0.0
    llm = ChatOllama(model=modelo, temperature=temperature, seed=42)
    return RespostaOut(resposta=llm.invoke(prompt).content or "")


@app.get("/selecoes")
def selecoes() -> dict[str, list[str]]:
    """Lista as seleções conhecidas no corpus (sem chamar o LLM)."""
    return {"selecoes": sorted(_SELECOES)}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
