# Tema 04 — Tools e tool-calling

## Por que tools

Um LLM sozinho só sabe o que estava nos dados de treino e no prompt. Uma **tool**
(ferramenta) é uma função Python que você entrega ao modelo para ele **consultar dados**
ou **executar ações** — buscar em um banco, chamar uma API, somar números. O LLM não roda
a função: ele decide **quando** chamá-la e **com quais argumentos**; quem executa é o seu
código.

Neste tema as tools consultam o **corpus** de futebol feminino (ex.: títulos de uma seleção).

## Declarar uma tool com `@tool`

O decorador `@tool` de `langchain-core` transforma uma função em uma tool. O _docstring_ e
os tipos viram a descrição que o modelo lê para decidir se e como chamá-la:

```python
@tool
def titulos_da_selecao(nome: str) -> str:
    """Retorna os títulos conhecidos de uma seleção de futebol feminino."""
    ...
```

## `bind_tools` + o laço de tool-calling

1. `llm.bind_tools([titulos_da_selecao, ...])` informa as tools ao modelo.
2. Você chama o modelo. Se ele decidir usar uma tool, a resposta vem **sem texto final** e
   com uma lista `tool_calls` (nome + argumentos).
3. **Seu código** executa a tool pedida e devolve o resultado como uma `ToolMessage`.
4. Você chama o modelo de novo, agora com o resultado da tool no histórico, e ele produz a
   resposta final em linguagem natural.

Esse ciclo (chamar → executar tool → devolver resultado → chamar de novo) é o **laço de
tool-calling**. No `resumo.py` ele é feito **manualmente** para o mecanismo ficar explícito;
nos temas de agentes (camada 3) esse laço é automatizado.

## No projeto (`projeto/`)

Cada tool é exposta como uma **port de domínio** (ex.: `ConsultaTitulos`), implementada por
um adapter que lê o corpus. O **orquestrador** do laço de tool-calling fica no
`application/`, e o cliente LLM (com `bind_tools`) no `infrastructure/`. Assim o laço é
testável com um LLM fake que "pede" uma tool e depois responde.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama
```
