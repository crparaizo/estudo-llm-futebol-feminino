# Tema 01 — LLM local com o cliente cru `ollama`

## A ideia

Um **LLM (Large Language Model)** é um modelo que, dado um texto de entrada (o _prompt_),
prevê a continuação mais provável, token a token. Rodando **localmente** com o
[Ollama](https://ollama.com), você não depende de nuvem, não paga por token e mantém os
dados na sua máquina — ótimo para estudar e experimentar.

Neste primeiro tema usamos o **cliente cru** `ollama` (a biblioteca oficial em Python),
sem nenhuma camada de orquestração. A partir do tema 02 passamos a usar `langchain-ollama`;
aqui o objetivo é ver o que acontece "no osso".

## Ollama em uma frase

O Ollama é um servidor local que baixa, gerencia e serve modelos. Com `ollama serve` ativo,
a biblioteca Python conversa com ele via HTTP. Os modelos deste estudo:

- `qwen3:0.6b` — **principal**, cabe 100% na GPU, é o padrão.
- `qwen3:1.7b`, `llama3.2:3b`, `qwen3:4b` — maiores, usam CPU.
- `nomic-embed-text` — dedicado a **embeddings**.

## Dois recursos

### 1. Chat (`ollama.chat`)

Recebe uma lista de mensagens com papéis (`system`, `user`, `assistant`) e devolve a
resposta do modelo. A mensagem `system` define o comportamento; a `user` traz a pergunta.
No `resumo.py`, ancoramos a resposta em um trecho do corpus para obter respostas factuais.

### 2. Embeddings (`ollama.embeddings`)

Converte um texto em um **vetor** de números que captura seu significado. Textos parecidos
geram vetores próximos. É a base da busca semântica usada nos temas de KB (05) e RAG (06).

## Parâmetros de geração

Vão no dicionário `options`. Ajustá-los é parte central do estudo:

| Parâmetro | Efeito |
|-----------|--------|
| `temperature` | Aleatoriedade. `0.0` é determinístico; valores altos deixam mais criativo. |
| `top_p` | Amostragem por núcleo: considera só a fração mais provável da distribuição. |
| `num_ctx` | Tamanho da janela de contexto, em tokens. |
| `num_predict` | Máximo de tokens na resposta. |
| `seed` | Semente aleatória; fixe para reproduzir a mesma saída. |

No `resumo.py` esses valores ficam na dataclass `ParametrosLLM` — mude lá e observe o efeito.

## No projeto (`projeto/`)

O mesmo caso de uso ("responder pergunta factual sobre seleções") aparece em arquitetura
hexagonal leve: a _port_ `GeradorDeTexto` fica no `domain/`, o `OllamaChatAdapter` no
`infrastructure/` (único lugar que importa `ollama`), e o caso de uso no `application/`.
Os testes usam um adapter **fake**, então rodam sem Ollama.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/**/*.py   # sempre
cd projeto && .venv/Scripts/python -m pytest        # testes (fake, sem Ollama)
.venv/Scripts/python resumo.py                       # execução real (precisa de Ollama)
```
