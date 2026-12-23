"""Resumo executável — Tema 04: tools e tool-calling.

Uma tool é uma função que entregamos ao LLM para consultar dados ou agir. O modelo
decide QUANDO chamá-la e com quais argumentos; quem EXECUTA é o nosso código. Aqui
as tools consultam o corpus de futebol feminino.

O laço de tool-calling é feito MANUALMENTE para o mecanismo ficar explícito:
  1. chamamos o modelo com as tools "amarradas" (bind_tools);
  2. se ele pedir uma tool, executamos e devolvemos o resultado (ToolMessage);
  3. chamamos de novo para obter a resposta final.

Pré-requisitos: `ollama serve` ativo e o modelo qwen3:0.6b baixado.
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from langchain_core.messages import HumanMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

MODELO = "qwen3:0.6b"

# Dados do corpus (shared/corpus/futebol_feminino.md), expostos via tool.
# Fonte: FIFA Women's World Cup — Wikipedia.
_TITULOS_COPA = {
    "estados unidos": "4 títulos da Copa do Mundo (1991, 1999, 2015, 2019)",
    "alemanha": "2 títulos da Copa do Mundo (2003, 2007)",
    "japão": "1 título da Copa do Mundo (2011)",
    "noruega": "1 título da Copa do Mundo (1995)",
    "espanha": "1 título da Copa do Mundo (2023)",
    "brasil": "nenhum título da Copa do Mundo; melhor campanha: vice em 2007",
}


@tool
def titulos_da_selecao(nome: str) -> str:
    """Retorna os títulos de Copa do Mundo de uma seleção de futebol feminino pelo nome."""
    return _TITULOS_COPA.get(nome.strip().lower(), f"Sem dados sobre a seleção '{nome}'.")


def _construir_llm(overrides: dict | None = None) -> ChatOllama:
    """Monta o ChatOllama do tema; ``overrides`` sobrescreve os defaults.

    ``None`` preserva os defaults (tool-calling determinístico). Chaves aceitas:
    ``modelo`` (vira ``model``) e ``temperature``.
    """
    kwargs = {"model": MODELO, "temperature": 0.0, "seed": 42}
    overrides = dict(overrides or {})
    if "modelo" in overrides:
        kwargs["model"] = overrides.pop("modelo")
    kwargs.update(overrides)
    return ChatOllama(**kwargs)


def main(overrides: dict | None = None) -> None:
    tools = [titulos_da_selecao]
    tools_por_nome = {t.name: t for t in tools}

    llm = _construir_llm(overrides)
    llm_com_tools = llm.bind_tools(tools)

    mensagens = [HumanMessage("Quantos títulos de Copa do Mundo a Espanha tem?")]

    # Passo 1: o modelo decide se chama alguma tool.
    resposta = llm_com_tools.invoke(mensagens)
    mensagens.append(resposta)

    # Passo 2: executamos cada tool pedida e devolvemos o resultado.
    for chamada in resposta.tool_calls:
        ferramenta = tools_por_nome[chamada["name"]]
        resultado = ferramenta.invoke(chamada["args"])
        print(f"[tool {chamada['name']}({chamada['args']}) -> {resultado}]")
        mensagens.append(ToolMessage(content=str(resultado), tool_call_id=chamada["id"]))

    # Passo 3: resposta final, já com o resultado da tool no histórico.
    if resposta.tool_calls:
        final = llm_com_tools.invoke(mensagens)
        print(f"Resposta: {final.content}")
    else:
        print(f"Resposta (sem tool): {resposta.content}")


if __name__ == "__main__":
    main()
