# Tema 02 — LangChain básico com Ollama (LCEL)

## Por que LangChain

No tema 01 falamos com o LLM pelo cliente cru: montamos a lista de mensagens na mão e
lemos a resposta de um dicionário. O **LangChain** padroniza esses passos em componentes
reutilizáveis e os conecta com a **LCEL** (LangChain Expression Language), a sintaxe de
pipe `|`. A partir deste tema usamos o pacote `langchain-ollama`.

## As três peças do pipeline mínimo

1. **`ChatPromptTemplate`** — um molde de prompt com variáveis (`{pergunta}`). Separar o
   molde dos dados deixa o prompt reaproveitável e testável.
2. **`ChatOllama`** — o modelo de chat servido pelo Ollama. É no **construtor** que você
   expõe os parâmetros (`model`, `temperature`, `top_p`, `num_ctx`, `num_predict`, `seed`).
3. **`StrOutputParser`** — extrai o texto puro da resposta do modelo (um `AIMessage`),
   devolvendo uma `str`.

## LCEL: `prompt | llm | parser`

A LCEL compõe os três em uma única _chain_:

```python
chain = prompt | llm | parser
chain.invoke({"pergunta": "..."})
```

O operador `|` liga a saída de um componente à entrada do próximo, como um _pipe_ do shell.
A chain resultante tem uma interface uniforme (`invoke`, `stream`, `batch`), o que facilita
trocar peças e escalar depois.

## Parâmetros no construtor do `ChatOllama`

```python
ChatOllama(
    model="qwen3:0.6b",
    temperature=0.2,
    top_p=0.9,
    num_ctx=2048,
    num_predict=256,
    seed=42,
)
```

Mesmos parâmetros do tema 01, agora expostos de forma declarativa. Ajuste e compare.

## No projeto (`projeto/`)

A chain é encapsulada atrás de uma **port de aplicação** (`AssistenteFutebol`), com o
adapter `LangChainOllamaAdapter` em `infrastructure/` — único lugar que importa LangChain.
O caso de uso só conhece a port, então os testes usam um adapter fake sem Ollama.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama
```
