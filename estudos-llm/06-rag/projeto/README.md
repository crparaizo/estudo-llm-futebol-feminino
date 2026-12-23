# Projeto — Tema 06 (RAG)

O RAG como **composição** de duas ports: o `Retriever` (padrão do tema 05) e o
`GeradorDeResposta` (padrão do tema 02). O caso de uso `ResponderComRAG` orquestra
retrieve → augment → generate.

## Estrutura

```
src/futebol_rag/
├── domain/          # entidades (TrechoRecuperado, RespostaRAG) + ports Retriever e GeradorDeResposta
│                    # (não importa chromadb/langchain)
├── application/     # caso de uso ResponderComRAG
├── infrastructure/  # ChromaRetriever, OllamaGerador, config, loader do corpus
└── interfaces/      # CLI
tests/               # retriever e gerador fake (sem Ollama/Chroma)
```

O diretório de persistência do Chroma (`.chroma/`) é gerado em tempo de execução e
ignorado pelo git.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest
PYTHONPATH=src .venv/Scripts/python -m futebol_rag.interfaces.cli   # precisa de Ollama + qwen3:0.6b + nomic-embed-text
```
