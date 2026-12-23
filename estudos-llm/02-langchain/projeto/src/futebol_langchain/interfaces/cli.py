"""CLI: monta as dependências e executa o caso de uso."""

from __future__ import annotations

import sys

from futebol_langchain.application.responder_sobre_selecoes import ResponderSobreSelecoes
from futebol_langchain.infrastructure.config import ParametrosLLM
from futebol_langchain.infrastructure.fatos_corpus import FATOS_FUTEBOL_FEMININO
from futebol_langchain.infrastructure.langchain_ollama_adapter import LangChainOllamaAdapter


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    pergunta = " ".join(argv) or "Qual seleção sediará a Copa do Mundo Feminina de 2027?"

    assistente = LangChainOllamaAdapter(ParametrosLLM())
    caso_de_uso = ResponderSobreSelecoes(assistente, FATOS_FUTEBOL_FEMININO)

    print(caso_de_uso.executar(pergunta))


if __name__ == "__main__":
    main()
