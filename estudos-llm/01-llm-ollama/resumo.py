"""Resumo executável — Tema 01: LLM local com o cliente CRU `ollama`.

O essencial para entender como falar com um LLM rodando localmente no Ollama,
sem nenhuma biblioteca de orquestração (nada de LangChain aqui). Dois recursos:

1. Chat (`ollama.chat`) — geração de texto a partir de mensagens.
2. Embeddings (`ollama.embeddings`) — vetor numérico que representa um texto.

A partir do tema 02 passamos a usar `langchain-ollama`; este tema fica proposital-
mente no cliente cru para você ver o que a abstração esconde.

Pré-requisitos: `ollama serve` ativo e os modelos baixados (ver README raiz).
Execução real: `.venv/Scripts/python resumo.py`
"""

from __future__ import annotations

from dataclasses import dataclass

import ollama

# Modelo PRINCIPAL: cabe 100% na GPU, é o padrão do estudo.
MODELO_CHAT = "qwen3:0.6b"
# Modelo dedicado a embeddings.
MODELO_EMBEDDING = "nomic-embed-text"


# ---------------------------------------------------------------------------
# Parâmetros de geração do LLM.
#
# No cliente cru, os parâmetros vão no dicionário `options` da chamada. Ficam
# aqui reunidos num objeto de config para você experimentar ajustes com clareza.
# Descomente/edite os valores para ver o efeito:
#
#   temperature  -> aleatoriedade (0.0 = determinístico; valores altos = criativo).
#   top_p        -> amostragem por núcleo (fração da massa de probabilidade).
#   num_ctx      -> tamanho da janela de contexto (tokens).
#   num_predict  -> máximo de tokens gerados na resposta.
#   seed         -> semente; fixe para reprodutibilidade.
# ---------------------------------------------------------------------------
@dataclass
class ParametrosLLM:
    temperature: float = 0.2
    top_p: float = 0.9
    num_ctx: int = 2048
    num_predict: int = 256
    seed: int = 42

    def como_options(self) -> dict:
        """Converte para o formato `options` esperado pelo cliente `ollama`."""
        return {
            "temperature": self.temperature,
            "top_p": self.top_p,
            "num_ctx": self.num_ctx,
            "num_predict": self.num_predict,
            "seed": self.seed,
        }


# Fatos do corpus (shared/corpus/futebol_feminino.md) usados como contexto.
# Fonte: FIFA Women's World Cup / Marta (footballer) — Wikipedia.
CONTEXTO_CORPUS = (
    "Marta (Marta Vieira da Silva) é a maior artilheira da história das Copas do "
    "Mundo de futebol, com 17 gols (recorde entre homens e mulheres). Foi eleita a "
    "melhor jogadora do mundo pela FIFA seis vezes. Os Estados Unidos são a seleção "
    "mais vitoriosa da Copa do Mundo Feminina, com 4 títulos (1991, 1999, 2015, 2019)."
)


def responder_pergunta(
    pergunta: str, params: ParametrosLLM, modelo: str | None = None
) -> str:
    """Faz uma pergunta factual ao LLM, ancorada no contexto do corpus.

    ``modelo`` opcional sobrescreve ``MODELO_CHAT``; ``None`` usa o padrão.
    """
    resposta = ollama.chat(
        model=modelo or MODELO_CHAT,
        messages=[
            {
                "role": "system",
                "content": (
                    "Você responde em português do Brasil, de forma curta e factual, "
                    "usando SOMENTE o contexto fornecido. Se não souber, diga que não sabe."
                ),
            },
            {"role": "user", "content": f"Contexto:\n{CONTEXTO_CORPUS}\n\nPergunta: {pergunta}"},
        ],
        options=params.como_options(),
    )
    return resposta["message"]["content"]


def gerar_embedding(texto: str) -> list[float]:
    """Gera o vetor de embedding de um texto (base para KB/RAG nos temas 05/06)."""
    resposta = ollama.embeddings(model=MODELO_EMBEDDING, prompt=texto)
    return resposta["embedding"]


def executar(overrides: dict | None = None) -> str:
    """Ponto de entrada parametrizável: aplica ``overrides`` sobre os defaults.

    ``overrides=None`` reproduz exatamente o comportamento padrão do tema. Quando
    for um dict, as chaves de ``ParametrosLLM`` (temperature, top_p, num_ctx,
    num_predict) sobrescrevem os defaults e a chave ``modelo`` troca o modelo de
    chat. Devolve a resposta do LLM e também a imprime.
    """
    overrides = overrides or {}
    campos_validos = {"temperature", "top_p", "num_ctx", "num_predict"}
    kwargs = {k: v for k, v in overrides.items() if k in campos_validos}
    params = ParametrosLLM(**kwargs)
    modelo = overrides.get("modelo")

    pergunta = "Quem é a maior artilheira da história das Copas do Mundo?"
    resposta = responder_pergunta(pergunta, params, modelo=modelo)
    print(f"Pergunta: {pergunta}")
    print(f"Resposta: {resposta}")
    return resposta


def main() -> None:
    print("== Chat (cliente cru ollama) ==")
    executar()
    print()

    print("== Embeddings ==")
    vetor = gerar_embedding("Marta é a maior artilheira das Copas do Mundo.")
    print(f"Dimensão do vetor: {len(vetor)}")
    print(f"Primeiros valores: {vetor[:5]}")


if __name__ == "__main__":
    main()
