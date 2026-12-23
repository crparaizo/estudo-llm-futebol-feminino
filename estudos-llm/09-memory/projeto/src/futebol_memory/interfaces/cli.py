"""CLI: conversa de dois turnos demonstrando a memória entre eles."""

from __future__ import annotations

from futebol_memory.application.conversa import Conversa
from futebol_memory.infrastructure.config import ParametrosLLM, ParametrosMemoria
from futebol_memory.infrastructure.memoria_em_memoria import MemoriaEmMemoria
from futebol_memory.infrastructure.ollama_chat_adapter import OllamaChatAdapter


def main() -> None:
    conversa = Conversa(
        memoria=MemoriaEmMemoria(janela=ParametrosMemoria().janela),
        modelo=OllamaChatAdapter(ParametrosLLM()),
    )
    thread = "conversa-futebol"

    for pergunta in (
        "Quem é a maior artilheira das Copas do Mundo femininas?",
        "E quantos gols ela tem?",  # 'ela' depende da memória do turno anterior.
    ):
        resposta = conversa.responder(thread, pergunta)
        print(f"Você: {pergunta}")
        print(f"Bot:  {resposta}\n")


if __name__ == "__main__":
    main()
