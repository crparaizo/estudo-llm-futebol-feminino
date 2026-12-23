# Tema 08 — LangGraph (grafos de estado)

## Por que um grafo

Um fluxo de LLM raramente é uma linha reta: ele classifica, ramifica, repete passos e
às vezes volta atrás. O **LangGraph** modela isso como um **grafo de estado** em vez de
uma cadeia linear. Você descreve os passos (nós) e como eles se conectam (arestas), e o
runtime executa o grafo propagando um estado compartilhado.

## State (estado)

O **state** é a memória que flui pelo grafo. Aqui é um `TypedDict`:

```python
class EstadoDaConversa(TypedDict):
    pergunta: str
    categoria: str
    resposta: str
```

Cada nó recebe o estado atual e devolve um dicionário **parcial** com só as chaves que
mudou. O LangGraph funde esse retorno no estado (por padrão, sobrescrevendo a chave).

## Nós (nodes)

Um **nó** é uma função `estado -> estado_parcial`. É a unidade de trabalho: pode ser uma
chamada de LLM, uma consulta a dados ou uma decisão. No exemplo:

- `classificar` — rotula a pergunta (`titulos` ou `jogadora`);
- `responder_titulos` / `responder_jogadora` — chamam o LLM com o contexto certo.

## Arestas e arestas condicionais

- **Aresta normal** (`add_edge(A, B)`): ao terminar A, vá sempre para B.
- **Aresta condicional** (`add_conditional_edges`): após o nó, uma função decide o
  próximo destino lendo o estado. É o `if/else` do grafo.

```python
grafo.add_conditional_edges(
    "classificar",
    rotear,                       # função que devolve "titulos" ou "jogadora"
    {"titulos": "titulos", "jogadora": "jogadora"},
)
```

`START` e `END` são nós especiais que marcam a entrada e a saída do grafo.

## No projeto (`projeto/`)

Os nós viram **casos de uso** em `application/`, operando sobre uma port `ModeloDeTexto`
definida no domínio. O LLM (ChatOllama) é um **adapter** em `infrastructure/`. Assim o
grafo é testável com um modelo fake, sem Ollama.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # requer ollama serve + qwen3:0.6b
```
