# Interface visual dos estudos de LLM

Um único app [Streamlit](https://streamlit.io) que agrega os **16 temas** do repositório em
uma interface local. Serve para estudar cada assunto de forma visual — tanto de maneira
**isolada** (navegando tema a tema) quanto **agregada** (o conjunto inteiro num só lugar) — e
para **executar** cada tema ao vivo contra o Ollama local.

Tudo em **português do Brasil**. A interface roda **localmente** e não substitui os temas: ela
reutiliza o código de cada `resumo.py` e **não duplica** nenhuma lógica de LLM.

## Objetivo e visão geral

A barra lateral lista os 16 temas (01 → 16). Ao escolher um tema, a página mostra:

- **Didática**: o `resumo.md` renderizado e o código do `resumo.py` dentro de um expander.
- **Execução ao vivo**: um painel que, se o Ollama estiver disponível, oferece controles de
  parâmetros e um botão que roda o tema e exibe a saída (ou o erro) e a duração.

Se o Ollama estiver offline, os temas que dependem do modelo mostram um aviso e **não** exibem
o botão de execução — a parte didática continua acessível.

## Arquitetura (hexagonal leve)

A interface segue a mesma convenção de _ports & adapters_ do repositório: o Streamlit é só a
**borda**. A regra transversal é que **`ui/` não contém lógica de LLM** nem fala com o Ollama
direto — ela só consome o registro e os executores.

```
interface/
├── app.py                         # entrada: st.set_page_config + sidebar + página do tema
├── requirements.txt               # superconjunto das deps dos 16 temas + Streamlit + pytest
├── .streamlit/config.toml         # tema visual (light, primaryColor verde)
├── src/interface_estudos/
│   ├── dominio/                   # Tema e ParametrosLLM (dataclasses; sem Streamlit)
│   ├── execucao/                  # executores (import/subprocesso/http), status do Ollama, ResultadoExecucao
│   ├── registro/                  # registro_temas.py (TEMAS, obter) + temas/tema_01..tema_16.py (construir())
│   └── ui/                        # SÓ Streamlit: componentes, sidebar, pagina_tema (sem lógica de LLM)
└── tests/                         # pytest com fakes (rodam sem Ollama)
```

Fluxo: `app.main()` monta a `sidebar` (escolhe o `Tema`) e chama `pagina_tema.render_pagina(tema)`.
A página lê `tema.caminho_resumo_md`/`tema.caminho_resumo_py` para a didática, usa
`ollama_status.ollama_disponivel()` para decidir se oferece execução e, no botão, chama
`tema.executor(parametros)` — que devolve um `ResultadoExecucao(ok, saida, erro, duracao_s)`.

O `app.py` insere `src/` no `sys.path` no topo, então `streamlit run app.py` funciona sem
`PYTHONPATH`. O pacote é importável como `interface_estudos` via `PYTHONPATH=src`.

## Dependências

Há um **único** `requirements.txt` com o **superconjunto** das dependências dos 16 temas, mais
`streamlit` e `pytest`. Os temas convivem num **venv único** porque todos os
`requirements.txt` dos temas fixam o mesmo _major_ (langchain 1.x, langchain-ollama 1.x,
pydantic 2.x, chromadb 1.x, mcp 2.x, fastapi 0.168.x): não há conflito de versão, então dá para
importar e rodar qualquer tema no mesmo ambiente. Foi exatamente por isso que o padrão de
execução é **import direto** (ver tabela abaixo).

## Como rodar

No Windows, o Python do venv fica em `.venv/Scripts/python`. Use sempre o _launcher_ `py -3.12`.

```bash
# a partir de estudos-llm/interface/
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m streamlit run app.py
```

O navegador abre o app. Escolha um tema na barra lateral e explore a didática e/ou a execução.

## Estratégia de execução por tema

Cada tema é adaptado por um módulo `registro/temas/tema_NN.py` que expõe `construir() -> Tema`.
O campo `estrategia` define como o tema é executado:

| Estratégia | Temas | Como funciona | Por quê |
|------------|-------|---------------|---------|
| `import` | 01–06, 08–16 | Carrega o `resumo.py` do tema e roda seu `main()` no mesmo processo, capturando `stdout`/`stderr`. | Todas as deps convivem no venv único, então o import direto é o caminho mais simples e uniforme. |
| `subprocesso` | 07 | Roda o `resumo.py` do tema em um processo filho (stdio) via `.venv/Scripts/python` (ou `sys.executable`). | O tema 07 (MCP) já auto-spawna um servidor stdio por design; rodá-lo em subprocesso respeita esse padrão. |
| `http` | 12 | Sobe o `app` FastAPI do tema com `uvicorn` em uma porta livre, faz polling até responder, chama os endpoints (`GET /selecoes`, `POST /perguntar`) e encerra o processo no `finally`. | O tema 12 (Backend for Agents) é um backend HTTP ao vivo; validá-lo exige subir o servidor e chamar as rotas de verdade. |

Os controles de parâmetros na UI são **aplicados de verdade**: a página passa o
`ParametrosLLM` escolhido ao `tema.executor(parametros)`, e cada executor propaga esses
valores até o ponto de entrada parametrizável do `resumo.py` (o `main()` de cada tema aceita
os parâmetros), que por sua vez os entrega ao cliente Ollama. Quando nenhum parâmetro é
alterado, o tema roda com os mesmos _defaults_ de antes — o comportamento padrão não muda.

### Parâmetros por tema

Cada tema expõe só os campos que fazem sentido para o seu `resumo.py` (o conjunto bate com o
`parametros_configuraveis` do `Tema` em `TEMAS`):

| Tema | Parâmetros aplicados na UI | Observações |
|------|----------------------------|-------------|
| 01, 02 | `modelo`, `temperature`, `top_p`, `num_ctx`, `num_predict` | Conjunto completo de geração. |
| 06 | `modelo`, `temperature`, `top_p`, `num_ctx` | Sem `num_predict`. |
| 03, 14, 16 | `modelo`, `temperature`, `num_ctx` | — |
| 04, 08, 09, 10, 11 | `modelo`, `temperature` | — |
| 12 | `modelo`, `temperature` | Enviados no corpo HTTP das chamadas ao backend FastAPI. |
| 15 | `modelo`, `temperature` | Referem-se ao modelo **avaliado**; o juiz é fixo em `qwen3:4b`. |
| 05 | _(nenhum)_ | Usa Ollama só para **embeddings** (`nomic-embed-text`); sem parâmetros de geração. |
| 07 | _(nenhum)_ | MCP via subprocesso; não usa Ollama, logo sem parâmetros de LLM. |
| 13 | _(nenhum)_ | Só gera/valida JSONL; não usa Ollama. |

## Aviso: tema 15 é lento

O tema **15 (LLM as a judge)** usa o modelo juiz `qwen3:4b` e pode levar **mais de 15 minutos**.
Na interface ele vem marcado como lento: antes de liberar o botão de execução, a UI exige uma
**confirmação** (checkbox) com o aviso de duração. Não rode esse tema esperando resposta rápida.

## Como validar

### Ao vivo (com Ollama)

Para executar os temas de verdade você precisa do Ollama ativo e dos modelos baixados:

```bash
ollama serve
ollama pull qwen3:0.6b          # PRINCIPAL (padrão)
ollama pull qwen3:1.7b
ollama pull llama3.2:3b
ollama pull qwen3:4b            # juiz do tema 15 (lento)
ollama pull nomic-embed-text    # embeddings (KB/RAG)
```

Com o Ollama no ar, abra o app, escolha um tema com execução e clique em **Executar tema**.

### Sem Ollama (compilação + testes)

A validação que **não** exige GPU/Ollama confirma que tudo importa, compila e os testes com
fakes passam:

```bash
# compilar todos os .py novos
py -3.12 -m py_compile app.py src/interface_estudos/**/*.py tests/*.py

# imports sem exceção
PYTHONPATH=src .venv/Scripts/python -c "import streamlit; import interface_estudos; from interface_estudos.registro.registro_temas import TEMAS; assert len(TEMAS)==16"

# testes com fakes (nada de execução pesada real)
PYTHONPATH=src .venv/Scripts/python -m pytest
```

Os testes usam adapters/fakes e nunca chamam o Ollama, então rodam em qualquer máquina.
