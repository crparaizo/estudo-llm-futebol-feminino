"""Resumo executável — Tema 15: LLM como juiz (LLM-as-judge).

As métricas determinísticas (tema 14) não entendem paráfrase. Quando a qualidade é
semântica ("a resposta está correta e completa?"), usamos um LLM MAIOR como JUIZ para
avaliar as respostas de um modelo menor.

    modelo avaliado (qwen3:0.6b)  ->  resposta
                                          │
    modelo JUIZ (qwen3:4b)  + rubrica  ->  Veredito{nota 0-10, justificativa}

Pontos-chave:
- O juiz é um modelo MAIOR e DISTINTO do avaliado (qwen3:4b julga qwen3:0.6b). Usar o
  mesmo modelo para responder e julgar enviesa o resultado (auto-preferência).
- A RUBRICA no prompt fixa o critério (fidelidade ao gabarito), reduzindo subjetividade.
- Saída ESTRUTURADA com `with_structured_output(Veredito)`: nota e justificativa já
  chegam validadas (padrão do tema 03), fáceis de agregar.

Vieses conhecidos do juiz: preferência por respostas longas, posição, e pelo próprio
estilo. A rubrica e a temperatura 0 mitigam, mas não eliminam.

Pré-requisitos: `ollama serve` ativo e os modelos qwen3:0.6b E qwen3:4b baixados.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

import json
from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from pydantic import BaseModel, Field

MODELO_AVALIADO = "qwen3:0.6b"
MODELO_JUIZ = "qwen3:4b"

DATASET_JSONL = (
    Path(__file__).resolve().parents[1] / "13-dataset" / "data" / "avaliacao.jsonl"
)

RUBRICA = (
    "Você é um avaliador rigoroso de respostas sobre futebol feminino. Dê uma NOTA de 0 a "
    "10 comparando a RESPOSTA do modelo com a RESPOSTA ESPERADA (gabarito):\n"
    "- 10: factualmente igual ao gabarito (paráfrase aceita);\n"
    "- 5: parcialmente correta ou incompleta;\n"
    "- 0: incorreta, inventada ou fora do tema.\n"
    "Ignore diferenças de estilo; avalie só o conteúdo factual. Justifique em uma frase."
)


class Veredito(BaseModel):
    """Saída estruturada do juiz."""

    nota: int = Field(ge=0, le=10, description="Nota de 0 a 10")
    justificativa: str = Field(description="Uma frase explicando a nota")


def carregar_exemplos(limite: int = 3) -> list[dict]:
    exemplos: list[dict] = []
    with DATASET_JSONL.open(encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha:
                exemplos.append(json.loads(linha))
    return exemplos[:limite]


def responder(pergunta: str, overrides: dict | None = None) -> str:
    """Modelo menor (avaliado) responde a pergunta.

    ``overrides=None`` preserva os defaults. Chaves aceitas: ``modelo`` (vira
    ``model``) e ``temperature``. O JUIZ (qwen3:4b) permanece fixo por design.
    """
    kwargs = {
        "model": MODELO_AVALIADO,
        "temperature": 0.0,
        "num_ctx": 2048,
        "seed": 42,
    }
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    llm = ChatOllama(**kwargs)
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Responda em português do Brasil, de forma curta e factual."),
            ("human", "{pergunta}"),
        ]
    )
    return (prompt | llm | StrOutputParser()).invoke({"pergunta": pergunta})


def construir_juiz() -> object:
    """Modelo MAIOR (juiz) com saída estruturada no formato `Veredito`."""
    llm = ChatOllama(model=MODELO_JUIZ, temperature=0.0, num_ctx=4096, seed=42)
    return llm.with_structured_output(Veredito)


def main(overrides: dict | None = None) -> None:
    juiz = construir_juiz()
    exemplos = carregar_exemplos()

    print(f"Avaliado: {MODELO_AVALIADO}  |  Juiz: {MODELO_JUIZ}\n")
    soma = 0
    for i, exemplo in enumerate(exemplos, start=1):
        resposta = responder(exemplo["pergunta"], overrides)
        veredito: Veredito = juiz.invoke(
            f"{RUBRICA}\n\n"
            f"PERGUNTA: {exemplo['pergunta']}\n"
            f"RESPOSTA ESPERADA: {exemplo['resposta_esperada']}\n"
            f"RESPOSTA DO MODELO: {resposta}"
        )
        soma += veredito.nota
        print(f"[{i}] {exemplo['pergunta']}")
        print(f"    resposta: {resposta.strip()[:120]}")
        print(f"    nota: {veredito.nota}/10 — {veredito.justificativa}")

    print(f"\nNota média do juiz: {soma / len(exemplos):.1f}/10")


if __name__ == "__main__":
    main()
