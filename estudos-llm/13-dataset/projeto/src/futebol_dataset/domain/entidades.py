"""Entidades do domínio do dataset de avaliação.

`ExemploDeAvaliacao` faz parte do vocabulário do domínio, por isso mora aqui. pydantic
é lib de validação (não provedor de LLM), então o domínio pode usá-la sem ferir a regra
de isolamento (que proíbe ollama/langchain em domain/).
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class ExemploDeAvaliacao(BaseModel):
    """Um exemplo curado do dataset: pergunta, gabarito e o que o embasa."""

    pergunta: str = Field(min_length=1, description="O que será perguntado ao modelo/RAG")
    resposta_esperada: str = Field(min_length=1, description="Referência (gabarito)")
    contexto: str = Field(min_length=1, description="Trecho do corpus que embasa a resposta")
    palavras_chave: list[str] = Field(
        default_factory=list, description="Termos que uma boa resposta deve conter"
    )
    fonte: str = Field(min_length=1, description="Citação da origem factual no corpus")
