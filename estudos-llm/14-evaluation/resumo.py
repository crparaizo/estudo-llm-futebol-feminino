"""Resumo executável — Tema 14: avaliação offline com métricas determinísticas.

Com o dataset do tema 13 em mãos, avaliamos as respostas do modelo (qwen3:0.6b)
contra o gabarito usando MÉTRICAS DETERMINÍSTICAS (sem outro LLM):

    para cada exemplo:
        resposta = modelo(pergunta)
        exact_match        = resposta == resposta_esperada (normalizadas)
        substring_match    = resposta_esperada ⊂ resposta
        cobertura_chaves   = fração das palavras_chave presentes na resposta

O loop percorre o dataset, calcula as métricas e imprime um RELATÓRIO com `rich`.

Determinístico = o mesmo par (resposta, gabarito) sempre dá a mesma nota. É barato,
rápido e reprodutível, mas rígido: não entende paráfrase nem sinônimo (daí o tema 15,
LLM-as-judge). Use estas métricas como primeira linha de avaliação.

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado; o JSONL do tema 13.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

import unicodedata
from pathlib import Path

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from rich.console import Console
from rich.table import Table

MODELO_AVALIADO = "qwen3:0.6b"

# O dataset vive no tema 13 (conteúdo versionado).
DATASET_JSONL = (
    Path(__file__).resolve().parents[1] / "13-dataset" / "data" / "avaliacao.jsonl"
)


def normalizar(texto: str) -> str:
    """Normaliza para comparação: minúsculas, sem acentos e sem espaços nas pontas."""
    sem_acento = "".join(
        c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn"
    )
    return " ".join(sem_acento.lower().split())


def exact_match(resposta: str, esperada: str) -> bool:
    return normalizar(resposta) == normalizar(esperada)


def substring_match(resposta: str, esperada: str) -> bool:
    return normalizar(esperada) in normalizar(resposta)


def cobertura_chaves(resposta: str, palavras_chave: list[str]) -> float:
    if not palavras_chave:
        return 1.0
    resp = normalizar(resposta)
    presentes = sum(1 for chave in palavras_chave if normalizar(chave) in resp)
    return presentes / len(palavras_chave)


def carregar_dataset() -> list[dict]:
    """Lê o JSONL do tema 13 linha a linha (sem depender do projeto do tema 13)."""
    import json

    exemplos: list[dict] = []
    with DATASET_JSONL.open(encoding="utf-8") as arquivo:
        for linha in arquivo:
            linha = linha.strip()
            if linha:
                exemplos.append(json.loads(linha))
    return exemplos


def responder(pergunta: str, overrides: dict | None = None) -> str:
    """Chama o modelo avaliado (qwen3:0.6b) para responder a pergunta.

    ``overrides=None`` preserva os defaults. Chaves aceitas: ``modelo`` (vira
    ``model``), ``temperature`` e ``num_ctx``.
    """
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "Responda em português do Brasil, de forma curta e factual."),
            ("human", "{pergunta}"),
        ]
    )
    kwargs = {"model": MODELO_AVALIADO, "temperature": 0.0, "num_ctx": 2048, "seed": 42}
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    llm = ChatOllama(**kwargs)
    return (prompt | llm | StrOutputParser()).invoke({"pergunta": pergunta})


def main(overrides: dict | None = None) -> None:
    console = Console()
    dataset = carregar_dataset()

    tabela = Table(title=f"Avaliação offline — {MODELO_AVALIADO}")
    tabela.add_column("Pergunta", overflow="fold")
    tabela.add_column("Exact", justify="center")
    tabela.add_column("Substring", justify="center")
    tabela.add_column("Cobertura", justify="right")

    total_exact = 0
    total_substring = 0
    soma_cobertura = 0.0

    for exemplo in dataset:
        resposta = responder(exemplo["pergunta"], overrides)
        em = exact_match(resposta, exemplo["resposta_esperada"])
        sm = substring_match(resposta, exemplo["resposta_esperada"])
        cob = cobertura_chaves(resposta, exemplo.get("palavras_chave", []))

        total_exact += int(em)
        total_substring += int(sm)
        soma_cobertura += cob

        tabela.add_row(
            exemplo["pergunta"],
            "sim" if em else "nao",
            "sim" if sm else "nao",
            f"{cob:.0%}",
        )

    n = len(dataset)
    console.print(tabela)
    console.print(
        f"\n[bold]Resumo ({n} exemplos):[/bold] "
        f"exact={total_exact / n:.0%}  "
        f"substring={total_substring / n:.0%}  "
        f"cobertura média={soma_cobertura / n:.0%}"
    )


if __name__ == "__main__":
    main()
