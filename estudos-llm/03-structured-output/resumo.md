# Tema 03 — Saída estruturada (structured output)

## O problema

O LLM, por padrão, devolve **texto livre**. Isso é ótimo para ler, mas ruim quando a saída
precisa alimentar outro código: você teria que parsear a string na mão e torcer para o
formato não variar. A **saída estruturada** resolve isso pedindo ao modelo um objeto que
obedece a um **schema** definido por você.

## pydantic define o formato

Com **pydantic** você descreve o formato como uma classe tipada. Cada campo tem tipo e uma
descrição que ajuda o modelo a preenchê-lo:

```python
class FichaJogadora(BaseModel):
    nome: str = Field(description="Nome da jogadora")
    selecao: str = Field(description="Seleção nacional pela qual joga")
    gols_copa: int = Field(description="Total de gols em Copas do Mundo")
```

## `with_structured_output`

`ChatOllama.with_structured_output(FichaJogadora)` devolve um _runnable_ que, ao receber um
texto, retorna uma instância **já validada** de `FichaJogadora`:

```python
extrator = ChatOllama(model="qwen3:0.6b", temperature=0.0).with_structured_output(FichaJogadora)
ficha = extrator.invoke("Extraia a ficha de: Marta joga pelo Brasil, 17 gols em Copas.")
ficha.gols_copa  # -> 17 (int, não string)
```

Por baixo, o LangChain informa o schema ao modelo e converte a resposta no objeto pydantic;
se o modelo devolver algo fora do formato, a validação acusa. Use `temperature=0.0` para
extrações mais estáveis.

## No projeto (`projeto/`)

O modelo pydantic `FichaJogadora` fica no `domain/` (é parte do vocabulário do negócio). A
extração é um **caso de uso** (`ExtrairFichaJogadora`) que depende de uma port
`ExtratorDeFicha`; o adapter com `with_structured_output` fica em `infrastructure/`. Os
testes usam um extrator fake que devolve uma `FichaJogadora` fixa, sem Ollama.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama
```
