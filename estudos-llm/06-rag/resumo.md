# Tema 06 — RAG (Retrieval-Augmented Generation)

## O problema que o RAG resolve

Um LLM responde a partir do que "lembra" do treino: pode errar datas, inventar fatos
(alucinar) e não conhece o seu corpus privado. O **RAG** contorna isso buscando os trechos
certos antes de responder e entregando-os ao modelo como **contexto**. A resposta passa a
vir dos seus dados, com a fonte à mão.

## As três etapas

```
pergunta
   │
   ▼  RETRIEVE   → busca na KB (Chroma + embeddings do tema 05) os k trechos mais parecidos
   ▼  AUGMENT    → injeta esses trechos no prompt como "Contexto:"
   ▼  GENERATE   → o ChatOllama responde usando SOMENTE o contexto, e cita o trecho
resposta + fonte
```

1. **Retrieve** — a pergunta vira embedding e o vector store devolve os chunks vizinhos.
   Reaproveitamos exatamente o padrão de retrieval do tema 05 (`as_retriever`).
2. **Augment** — concatenamos os trechos num bloco de contexto e o colocamos no prompt,
   com a instrução de usar **só** o contexto (reduz alucinação).
3. **Generate** — a chain `prompt | llm | parser` produz a resposta final.

## Por que "usar SOMENTE o contexto"

A instrução no prompt do sistema evita que o modelo complete lacunas com "memória". Se a
resposta não está nos trechos recuperados, o modelo deve dizer que não sabe, o que torna as
respostas verificáveis contra a fonte.

## No projeto (`projeto/`)

O RAG é a **composição** de duas ports já conhecidas:

- a port de **retrieval** (`RepositorioDeConhecimento`, padrão do tema 05);
- a port de **geração** (`GeradorDeResposta`, padrão do tema 02).

O caso de uso **`ResponderComRAG`** orquestra retrieve → augment → generate sem conhecer
Chroma nem Ollama, então os testes usam um retriever fake e um gerador fake. Cada provedor
concreto fica isolado no seu adapter em `infrastructure/`.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama + qwen3:0.6b + nomic-embed-text
```
