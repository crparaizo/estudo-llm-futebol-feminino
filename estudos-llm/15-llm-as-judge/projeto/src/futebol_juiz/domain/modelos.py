"""Modelos de domínio do LLM-as-judge.

`CasoDeJulgamento` descreve o que o juiz recebe; `Veredito` é a saída estruturada do
juiz. pydantic é lib de validação (não provedor de LLM), então pode morar no domínio.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class CasoDeJulgamento(BaseModel):
    """Entrada do juiz: a pergunta, o gabarito e a resposta do modelo avaliado."""

    pergunta: str
    resposta_esperada: str
    resposta_modelo: str


class Veredito(BaseModel):
    """Saída estruturada do juiz: nota de 0 a 10 e justificativa em uma frase."""

    nota: int = Field(ge=0, le=10, description="Nota de 0 a 10")
    justificativa: str = Field(description="Uma frase explicando a nota")
