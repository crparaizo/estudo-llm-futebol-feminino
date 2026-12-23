# Tema 05 — Base de conhecimento (KB) com embeddings

## O que é uma KB

Uma **base de conhecimento** (KB) é uma coleção de documentos preparada para ser
pesquisada por **significado**, e não por palavra exata. Em vez de um `CTRL+F`, perguntamos
"o que há de parecido com isto?" e recebemos os trechos mais relevantes. É a peça que
alimenta o RAG do tema 06.

## As quatro etapas

```
documento  ->  chunks  ->  embeddings  ->  vector store  ->  busca por similaridade
 (corpus)     (dividir)    (vetores)       (chromadb)          (pergunta -> trechos)
```

### 1. Chunking (dividir em pedaços)

Documentos grandes não cabem inteiros no contexto do modelo e diluem a busca. Dividimos o
texto em **chunks** com o `RecursiveCharacterTextSplitter`, que tenta quebrar em fronteiras
naturais (parágrafos, linhas, frases) antes de cortar no meio.

Dois parâmetros importam:

- **`chunk_size`** — tamanho-alvo de cada pedaço (em caracteres). Pequeno demais perde
  contexto; grande demais traz ruído junto com a resposta.
- **`chunk_overlap`** — quantos caracteres se repetem entre pedaços vizinhos, para uma
  frase não ficar cortada exatamente na fronteira.

No resumo usamos `chunk_size=700` e `chunk_overlap=120`. Ajuste e compare a qualidade dos
trechos recuperados.

### 2. Embeddings (texto -> vetor)

Um **embedding** é um vetor de números que representa o significado de um texto. Textos
parecidos ficam perto no espaço vetorial. Aqui usamos o modelo local
`nomic-embed-text` via `OllamaEmbeddings` — é um modelo de **embeddings**, diferente de um
modelo de **chat** como o `qwen3:0.6b`.

### 3. Vector store (chromadb)

O **vector store** guarda os embeddings e sabe achar os vizinhos mais próximos de um vetor
de consulta. Usamos o **chromadb**, que persiste em disco localmente (sem servidor, sem
compilar). O diretório persistido (`.chroma/`) é ignorado pelo git.

### 4. Busca por similaridade

A pergunta também vira embedding; o store devolve os `k` chunks de vetor mais próximo
(`similarity_search(pergunta, k=2)`). Esses trechos são o "contexto" que o RAG vai usar.

## No projeto (`projeto/`)

O domínio define a port **`RepositorioDeConhecimento`** (indexar documentos e buscar
trechos). O adapter **`ChromaRepositorioDeConhecimento`**, em `infrastructure/`, é o único
lugar que importa chromadb/langchain. Assim os testes usam um repositório fake, em memória,
sem Ollama nem Chroma.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama + nomic-embed-text
```
