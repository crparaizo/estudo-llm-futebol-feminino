"""Resumo executável — Tema 03: saída estruturada (structured output).

Em vez de texto livre, pedimos ao LLM um objeto TIPADO. Definimos o formato com
um modelo pydantic (`FichaJogadora`) e usamos `ChatOllama.with_structured_output`
para que a resposta já venha validada nesse formato.

Útil quando a saída do LLM alimenta outro código (ex.: preencher um registro).

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

MODELO = "qwen3:0.6b"

# Texto do corpus (shared/corpus/futebol_feminino.md) de onde extrair os dados.
# Fonte: Marta (footballer) — Wikipedia / FIFA Women's World Cup — Wikipedia.
TEXTO_CORPUS = (
    "Marta (Marta Vieira da Silva) joga pela seleção do Brasil e é a maior artilheira "
    "da história das Copas do Mundo, com 17 gols."
)


class FichaJogadora(BaseModel):
    """Formato tipado que queremos extrair do texto."""

    nome: str = Field(description="Nome da jogadora")
    selecao: str = Field(description="Seleção nacional pela qual joga")
    gols_copa: int = Field(description="Total de gols marcados em Copas do Mundo")


def construir_extrator(overrides: dict | None = None) -> object:
    """Modelo de chat configurado para devolver uma `FichaJogadora`.

    ``overrides=None`` mantém os defaults do tema (extração determinística). Quando
    for um dict, as chaves ``modelo``/``temperature``/``num_ctx`` sobrescrevem.
    """
    kwargs = {"model": MODELO, "temperature": 0.0, "num_ctx": 2048, "seed": 42}
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    llm = ChatOllama(**kwargs)
    # with_structured_output amarra o schema pydantic à saída do modelo.
    return llm.with_structured_output(FichaJogadora)


def main(overrides: dict | None = None) -> None:
    extrator = construir_extrator(overrides)
    ficha: FichaJogadora = extrator.invoke(
        f"Extraia a ficha da jogadora do texto a seguir:\n{TEXTO_CORPUS}"
    )
    print(f"Tipo: {type(ficha).__name__}")
    print(f"Nome: {ficha.nome}")
    print(f"Seleção: {ficha.selecao}")
    print(f"Gols em Copas: {ficha.gols_copa}")


if __name__ == "__main__":
    main()
