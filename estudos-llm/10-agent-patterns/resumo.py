"""Resumo executável — Tema 10: padrões de agente (ReAct e Reflection).

Dois padrões clássicos, implementados À MÃO para o mecanismo ficar explícito:

ReAct (Reasoning + Acting): laço
    pensamento -> ação (tool) -> observação -> ... -> resposta
O LLM decide qual tool chamar; nós executamos e devolvemos a observação. Repete
até o modelo parar de pedir tools.

Reflection: depois da resposta do ReAct, pedimos ao LLM que CRITIQUE a própria
resposta e produza uma versão revisada.

As tools consultam o corpus de futebol feminino (títulos e artilheiras).

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

MODELO = "qwen3:0.6b"
MAX_ITERACOES = 5

# Dados do corpus (shared/corpus/futebol_feminino.md).
# Fonte: FIFA Women's World Cup / Marta (footballer) — Wikipedia.
_TITULOS = {
    "estados unidos": "4 (1991, 1999, 2015, 2019)",
    "alemanha": "2 (2003, 2007)",
    "japão": "1 (2011)",
    "noruega": "1 (1995)",
    "espanha": "1 (2023)",
    "brasil": "0 (melhor campanha: vice em 2007)",
}
_ARTILHEIRAS = {
    "marta": "17 gols (Brasil) — recorde da Copa do Mundo",
    "birgit prinz": "14 gols (Alemanha)",
    "abby wambach": "14 gols (EUA)",
    "cristiane": "11 gols (Brasil)",
}


@tool
def titulos_copa(selecao: str) -> str:
    """Nº de títulos de Copa do Mundo feminina de uma seleção, pelo nome."""
    return _TITULOS.get(selecao.strip().lower(), f"sem dados sobre '{selecao}'")


@tool
def gols_em_copas(jogadora: str) -> str:
    """Gols de uma jogadora na história das Copas do Mundo, pelo nome."""
    return _ARTILHEIRAS.get(jogadora.strip().lower(), f"sem dados sobre '{jogadora}'")


def _construir_llm(overrides: dict | None = None) -> ChatOllama:
    """Monta o ChatOllama do tema; ``overrides`` sobrescreve os defaults.

    ``None`` preserva os defaults (raciocínio determinístico). Chaves aceitas:
    ``modelo`` (vira ``model``) e ``temperature``.
    """
    kwargs = {"model": MODELO, "temperature": 0.0, "seed": 42}
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    return ChatOllama(**kwargs)


def react(pergunta: str, overrides: dict | None = None) -> str:
    """Laço ReAct: o LLM pensa/age com tools; nós observamos até a resposta final."""
    tools = [titulos_copa, gols_em_copas]
    tools_por_nome = {t.name: t for t in tools}
    llm = _construir_llm(overrides).bind_tools(tools)

    mensagens = [
        SystemMessage(
            "Você responde sobre futebol feminino usando SOMENTE as tools disponíveis. "
            "Chame as tools necessárias e depois responda em uma frase."
        ),
        HumanMessage(pergunta),
    ]

    for _ in range(MAX_ITERACOES):
        resposta = llm.invoke(mensagens)
        mensagens.append(resposta)

        if not resposta.tool_calls:
            return resposta.content  # resposta final: o modelo parou de agir.

        for chamada in resposta.tool_calls:  # observação de cada ação.
            try:
                obs = tools_por_nome[chamada["name"]].invoke(chamada["args"])
            except Exception as erro:  # modelo pequeno às vezes erra os argumentos.
                obs = f"erro ao executar a tool: {erro}"
            print(f"  [ação {chamada['name']}({chamada['args']}) -> {obs}]")
            mensagens.append(ToolMessage(content=str(obs), tool_call_id=chamada["id"]))

    return "Não foi possível concluir dentro do limite de iterações."


def reflection(pergunta: str, rascunho: str, overrides: dict | None = None) -> str:
    """Passo de reflexão: o LLM critica e revisa a própria resposta."""
    llm = _construir_llm(overrides)
    prompt = (
        f"Pergunta: {pergunta}\n"
        f"Resposta rascunho: {rascunho}\n\n"
        "Critique a resposta rascunho (está completa? correta? clara?) e, na última "
        "linha, escreva 'Resposta final:' seguida da versão revisada em uma frase."
    )
    return llm.invoke(prompt).content


def main(overrides: dict | None = None) -> None:
    pergunta = "Quantos gols a Marta tem em Copas e quantos títulos o Brasil tem?"

    print(f"Pergunta: {pergunta}\n")
    print("== ReAct ==")
    rascunho = react(pergunta, overrides)
    print(f"Rascunho: {rascunho}\n")

    print("== Reflection ==")
    revisada = reflection(pergunta, rascunho, overrides)
    print(revisada)


if __name__ == "__main__":
    main()
