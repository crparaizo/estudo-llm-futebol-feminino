"""Interface de linha de comando (CLI).

Camada de entrada: monta as dependências (adapter + fatos), injeta no caso de
uso e imprime a resposta. É aqui que o provedor concreto é escolhido.
"""

from __future__ import annotations

import sys

from futebol_llm.application.responder_pergunta_factual import ResponderPerguntaFactual
from futebol_llm.infrastructure.config import ParametrosLLM
from futebol_llm.infrastructure.fatos_corpus import FATOS_FUTEBOL_FEMININO
from futebol_llm.infrastructure.ollama_chat_adapter import OllamaChatAdapter


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    pergunta = " ".join(argv) or "Quem é a maior artilheira da história das Copas do Mundo?"

    # Montagem das dependências: o adapter Ollama satisfaz a port GeradorDeTexto.
    gerador = OllamaChatAdapter(ParametrosLLM())
    caso_de_uso = ResponderPerguntaFactual(gerador, FATOS_FUTEBOL_FEMININO)

    print(caso_de_uso.executar(pergunta))


if __name__ == "__main__":
    main()
