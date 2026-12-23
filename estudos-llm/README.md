# Estudos do ecossistema de LLMs — futebol feminino de seleções

Repositório didático em **Python 3.12** para estudar, na prática, os fundamentos do
ecossistema de LLMs (LangChain, LangGraph, MCP, RAG, KB, tools, skills, avaliação,
_LLM as a judge_, observabilidade, etc.). Tudo roda **localmente** via [Ollama](https://ollama.com),
e o domínio de todos os exemplos é **futebol feminino de seleções** (com foco na seleção
brasileira e nas principais seleções do mundo).

Os fatos usados nos exemplos vêm de um corpus único e versionado em
[`shared/corpus/futebol_feminino.md`](shared/corpus/futebol_feminino.md), montado a partir
de fontes públicas (cada bloco cita a sua fonte).

## Como estudar: 4 camadas, 16 temas

Os 16 temas são independentes em dependências de código, mas foram organizados em uma
ordem de aprendizado progressiva — comece pela camada 1 e avance.

### Camada 1 — Fundamentos

| Tema | Pasta | O que você aprende |
|------|-------|--------------------|
| 01 | `01-llm-ollama` | Falar com um LLM local pelo cliente **cru** `ollama` (chat e embeddings) e ajustar parâmetros (`temperature`, `top_p`, `num_ctx`, `num_predict`, `seed`). |
| 02 | `02-langchain` | LangChain básico: `ChatOllama`, `ChatPromptTemplate`, `StrOutputParser` e a composição LCEL `prompt \| llm \| parser`. |
| 03 | `03-structured-output` | Saída estruturada com **pydantic** e `with_structured_output` para extrair dados tipados. |
| 04 | `04-tool` | **Tools** com `@tool`, `bind_tools([...])` e o laço manual de _tool-calling_. |

### Camada 2 — Conhecimento e protocolos

| Tema | Pasta | O que você aprende |
|------|-------|--------------------|
| 05 | `05-kb` | Base de conhecimento (KB): chunking, embeddings (`nomic-embed-text`) e vector store (Chroma). |
| 06 | `06-rag` | RAG sobre a KB do tema 05: **retrieve → augment → generate** com citação do trecho. |
| 07 | `07-mcp` | Model Context Protocol: servidor + cliente via stdio, **tools** vs **resources**. |

### Camada 3 — Agentes

| Tema | Pasta | O que você aprende |
|------|-------|--------------------|
| 08 | `08-langgraph` | Orquestração com grafos de estado. |
| 09 | `09-memory` | Memória de conversa. |
| 10 | `10-agent-patterns` | Padrões de agentes. |
| 11 | `11-skills` | Skills. |
| 12 | `12-bfa` | Backend for Agents. |

### Camada 4 — Qualidade e operação

| Tema | Pasta | O que você aprende |
|------|-------|--------------------|
| 13 | `13-dataset` | Datasets (JSONL). |
| 14 | `14-evaluation` | Avaliação. |
| 15 | `15-llm-as-judge` | LLM como juiz. |
| 16 | `16-observability` | Observabilidade e tracing local. |

> As camadas 3 e 4 são entregues em features seguintes; as camadas 1 e 2 estabelecem as
> convenções que elas reutilizam.

## Estrutura de cada tema

Cada pasta de tema tem dois formatos de estudo — um resumo e um projeto completo:

```
NN-tema/
├── resumo.py          # resumo EXECUTÁVEL: o essencial em um único script
├── resumo.md          # resumo EXPLICATIVO: os conceitos em texto
├── requirements.txt   # dependências do tema (faixa compatível >=X,<X+1)
└── projeto/           # projeto estruturado em arquitetura hexagonal leve
```

### Convenção de arquitetura — hexagonal leve (_ports & adapters_)

Todo `projeto/` segue a mesma divisão de responsabilidades, com o **domínio de futebol
feminino no centro** e o provedor de LLM na borda:

```
projeto/
├── src/<pacote>/
│   ├── domain/          # entidades (Selecao, Jogadora, FatoHistorico) e PORTS (interfaces).
│   │                    # NUNCA importa ollama/langchain.
│   ├── application/     # casos de uso que orquestram domínio + ports.
│   ├── infrastructure/  # ADAPTERS concretos: é o ÚNICO lugar que fala com Ollama/LangChain.
│   └── interfaces/      # entrada do usuário (ex.: CLI).
├── tests/               # testes com adapters FAKE (rodam sem Ollama).
├── requirements.txt
├── README.md
└── .env.example
```

Regra transversal: o provedor LLM vive **só** em `infrastructure/`, atrás de uma _port_
definida em `domain/` (ou `application/`). Assim o domínio fica testável sem GPU e você pode
trocar o provedor sem tocar nas regras de negócio.

Os parâmetros do LLM (`temperature`, `top_p`, `num_ctx`, `num_predict`, `seed`) ficam em um
objeto de configuração (dataclass/pydantic) passado ao adapter — é lá que você experimenta
ajustes.

## Pré-requisitos

### Python 3.12

A máquina tem o `python` default em 3.14.4, que **não** é o alvo. Use sempre o _launcher_:

```bash
py -3.12 --version   # deve imprimir Python 3.12.x
```

### Ollama rodando localmente

Instale o [Ollama](https://ollama.com) e deixe o servidor ativo:

```bash
ollama serve
```

Baixe os modelos usados nos exemplos:

```bash
ollama pull qwen3:0.6b          # PRINCIPAL (cabe 100% na GPU; usado por padrão)
ollama pull qwen3:1.7b
ollama pull llama3.2:3b
ollama pull qwen3:4b            # maior; usado como juiz no tema 15
ollama pull nomic-embed-text    # embeddings (KB/RAG)
```

## Como preparar e rodar um tema

Cada tema tem o seu próprio ambiente virtual e `requirements.txt`. No Windows, o Python do
venv fica em `.venv/Scripts/python`.

```bash
cd 01-llm-ollama
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
```

### Validação

1. **Sempre** (não exige GPU/Ollama) — compilação de todos os `.py`:

   ```bash
   py -3.12 -m py_compile resumo.py projeto/**/*.py
   ```

2. **Testes** (onde houver `tests/`, usam adapters fake, sem Ollama):

   ```bash
   .venv/Scripts/python -m pytest
   ```

3. **Execução real contra o Ollama local** (precisa de `ollama serve` ativo e dos modelos):

   ```bash
   .venv/Scripts/python resumo.py
   ```

## Interface visual (Streamlit)

Além de rodar cada tema isolado pela linha de comando, o repositório traz uma **interface
visual agregada** em [`interface/`](interface/). É um único app [Streamlit](https://streamlit.io)
que roda **localmente** e reúne os 16 temas em um só lugar: a barra lateral lista os temas
(01 → 16) e, para o tema escolhido, a página mostra a parte **didática** (o `resumo.md` e o
código do `resumo.py`) e um painel de **execução ao vivo** contra o Ollama local. Como o
agregado já navega tema a tema, ele cobre tanto o estudo isolado de um assunto quanto a visão
do conjunto.

A interface tem o seu **próprio ambiente virtual** (um venv único em `interface/.venv/`, com
o superconjunto das dependências dos 16 temas) e **não duplica** nenhuma lógica de LLM: ela
apenas consome o código de cada tema. Os controles de parâmetros (`modelo`, `temperature`,
`top_p`, `num_ctx`, `num_predict`) **são aplicados de verdade** nas execuções ao vivo — a UI
os propaga até o cliente Ollama de cada tema, não são meramente visuais. Quais parâmetros cada
tema expõe (e as limitações, como o juiz fixo no tema 15 e os embeddings no tema 05), além dos
detalhes de arquitetura, estratégia de execução por tema e validação, estão em
[`interface/README.md`](interface/README.md).

### Preparar o venv da interface

No Windows, o Python do venv fica em `.venv/Scripts/python`:

```bash
cd interface
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
```

### Rodar a interface

A partir de `interface/` (o `app.py` já insere `src/` no `sys.path`, então **não** é preciso
setar `PYTHONPATH` para o `streamlit run`):

```bash
.venv/Scripts/python -m streamlit run app.py
```

### Pré-requisitos para execução ao vivo

A parte didática (textos e código) aparece sempre. Para **executar** um tema contra o modelo,
você precisa do Ollama ativo e dos modelos baixados — os mesmos [pré-requisitos](#pré-requisitos)
dos temas:

```bash
ollama serve
ollama pull qwen3:0.6b          # PRINCIPAL (usado por padrão)
ollama pull qwen3:1.7b
ollama pull llama3.2:3b
ollama pull qwen3:4b            # juiz do tema 15 (lento, >15 min)
ollama pull nomic-embed-text    # embeddings (KB/RAG)
```

Com o Ollama offline, a interface mostra um aviso e **esconde o botão de execução** dos temas
que dependem do modelo, mantendo a parte didática visível.

## Observações

- Comentários e documentação em **português do Brasil**.
- Os `.venv/`, `__pycache__/` e dados persistidos (ex.: chromadb) são ignorados pelo Git.
- Ao usar fatos do corpus, cite a fonte (o corpus já traz as referências).
