# Tema 13 — Dataset de avaliação (formato JSONL)

## Para que serve

Para medir a qualidade de um modelo ou de um RAG (temas 14 e 15) de forma repetível,
precisamos de um **dataset de avaliação**: um conjunto curado de exemplos com o gabarito.
Sem gabarito, não há como dizer se uma resposta está certa; com ele, a avaliação vira
um cálculo determinístico (tema 14) ou um julgamento por LLM (tema 15).

## O formato JSONL

JSONL = **JSON Lines**: um objeto JSON por linha.

```jsonl
{"pergunta": "...", "resposta_esperada": "...", "contexto": "...", "palavras_chave": ["..."], "fonte": "..."}
{"pergunta": "...", "resposta_esperada": "...", "contexto": "...", "palavras_chave": ["..."], "fonte": "..."}
```

Vantagens sobre um único array JSON:

- **Streaming**: dá para ler/processar uma linha de cada vez, sem carregar tudo na memória.
- **Append**: novos exemplos são acrescentados ao fim do arquivo.
- **Diff limpo no git**: cada exemplo ocupa uma linha, então o histórico mostra exatamente
  o que mudou. Por isso o JSONL é **conteúdo versionado** (em `data/`), não um artefato de build.

## Campos de cada exemplo

| Campo | Papel |
|-------|-------|
| `pergunta` | o que será perguntado ao modelo/RAG |
| `resposta_esperada` | a referência (gabarito) usada pelas métricas |
| `contexto` | o trecho do corpus que embasa a resposta (rastreabilidade) |
| `palavras_chave` | termos que uma boa resposta deve conter (métrica de cobertura, tema 14) |
| `fonte` | citação da origem factual no corpus |

A validação é feita com **pydantic** (`ExemploDeAvaliacao`): campos obrigatórios não vazios,
tipos corretos. Se uma linha do JSONL estiver malformada, a carga falha apontando a linha.

## Curadoria

Os exemplos são curados **à mão** a partir de `shared/corpus/futebol_feminino.md`. Isso é
proposital: o gabarito precisa ser confiável, então um humano escreve a `resposta_esperada`
e cita a `fonte`. Um dos exemplos tem resposta "não sei" de propósito, para testar se o
modelo admite falta de informação em vez de alucinar.

## No projeto (`projeto/`)

- `domain/` — a entidade `ExemploDeAvaliacao` (modelo pydantic) e a port `RepositorioDeDataset`.
- `infrastructure/` — `RepositorioJsonl`, o adapter que lê/grava o JSONL em disco.
- `application/` — `CurarDataset`, o caso de uso que valida e salva os exemplos.

Nenhuma camada importa Ollama/LangChain (este tema não chama o LLM).

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py projeto/tests/*.py
py -3.12 resumo.py                               # gera e valida o JSONL
py -3.12 -c "import json; [json.loads(l) for l in open('data/avaliacao.jsonl', encoding='utf-8') if l.strip()]"
cd projeto && .venv/Scripts/python -m pytest     # testes da carga/validação (sem Ollama)
```
