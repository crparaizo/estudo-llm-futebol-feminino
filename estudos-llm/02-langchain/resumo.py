"""Resumo executável — Tema 02: LangChain básico com Ollama (LCEL).

O pipeline mínimo do LangChain: um molde de prompt, o modelo de chat e um parser,
compostos com a LCEL (sintaxe de pipe `|`):

    chain = prompt | llm | parser

Diferente do tema 01 (cliente cru), aqui usamos `langchain-ollama`. Os parâmetros
do modelo são expostos no construtor do `ChatOllama`.

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

MODELO = "qwen3:0.6b"

# Fatos do corpus (shared/corpus/futebol_feminino.md).
# Fonte: FIFA Women's World Cup — Wikipedia.
CONTEXTO_CORPUS = (
    "A seleção do Brasil tem nove títulos da Copa América Feminina (recorde do torneio) "
    "e será sede da Copa do Mundo Feminina de 2027. A Alemanha é bicampeã mundial "
    "(2003 e 2007)."
)


def construir_chain(overrides: dict | None = None) -> object:
    """Monta a chain LCEL `prompt | llm | parser`.

    ``overrides=None`` mantém os parâmetros padrão do tema. Quando for um dict, as
    chaves presentes sobrescrevem os defaults (a chave ``modelo`` vira ``model``).
    """
    # 1. Molde de prompt com variáveis.
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "Você responde em português do Brasil, de forma curta e factual, usando "
                "SOMENTE o contexto. Se não souber, diga que não sabe.",
            ),
            ("human", "Contexto:\n{contexto}\n\nPergunta: {pergunta}"),
        ]
    )

    # 2. Modelo de chat: parâmetros expostos no construtor (ajuste e compare).
    kwargs = {
        "model": MODELO,
        "temperature": 0.2,
        "top_p": 0.9,
        "num_ctx": 2048,
        "num_predict": 256,
        "seed": 42,
    }
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    llm = ChatOllama(**kwargs)

    # 3. Parser: extrai o texto puro da resposta.
    parser = StrOutputParser()

    # LCEL: o pipe liga a saída de cada peça à entrada da próxima.
    return prompt | llm | parser


def main(overrides: dict | None = None) -> None:
    chain = construir_chain(overrides)
    pergunta = "Qual seleção sediará a Copa do Mundo Feminina de 2027?"
    resposta = chain.invoke({"contexto": CONTEXTO_CORPUS, "pergunta": pergunta})
    print(f"Pergunta: {pergunta}")
    print(f"Resposta: {resposta}")


if __name__ == "__main__":
    main()
