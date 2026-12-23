"""Modelos de domínio (pydantic) — o formato tipado do negócio.

`FichaJogadora` é parte do vocabulário do domínio, por isso mora aqui. pydantic é
uma lib de validação de dados, não um provedor de LLM, então o domínio pode usá-la
sem ferir a regra de isolamento (que proíbe ollama/langchain em domain/).
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class FichaJogadora(BaseModel):
    """Ficha tipada de uma jogadora, extraída de texto."""

    nome: str = Field(description="Nome da jogadora")
    selecao: str = Field(description="Seleção nacional pela qual joga")
    gols_copa: int = Field(description="Total de gols marcados em Copas do Mundo")
