# Tema 14 — Avaliação offline com métricas determinísticas

## A ideia

Com o dataset do tema 13 (perguntas + gabarito), medimos a qualidade das respostas do
modelo **qwen3:0.6b** de forma reprodutível. "Offline" = avaliamos contra um gabarito fixo,
sem usuário no meio; "determinística" = a mesma resposta sempre recebe a mesma nota.

```
dataset (tema 13)
   │   para cada exemplo:
   ▼   resposta = qwen3:0.6b(pergunta)
   ▼   nota     = métricas(resposta, resposta_esperada, palavras_chave)
relatório (rich)
```

## As métricas

| Métrica | O que mede | Saída |
|---------|-----------|-------|
| `exact_match` | resposta idêntica ao gabarito (normalizados) | 0 ou 1 |
| `substring_match` | o gabarito aparece como trecho na resposta | 0 ou 1 |
| `cobertura_chaves` | fração das `palavras_chave` presentes na resposta | 0.0 a 1.0 |

A **normalização** (minúsculas, sem acento, espaços colapsados) evita que diferenças de
caixa/acento contem como erro. `substring_match` e `cobertura_chaves` toleram respostas
mais longas que acertam o fato, o que é mais realista para um modelo pequeno do que exigir
igualdade literal.

## Limites (por que isto não basta)

Métricas determinísticas não entendem **paráfrase** nem **sinônimo**: "EUA" vs
"Estados Unidos", "quatro" vs "4". Uma resposta correta escrita de outro jeito pode receber
nota baixa. São baratas e rápidas, boas como **primeira linha** e para detectar regressões,
mas para julgar qualidade semântica usamos o **LLM-as-judge** (tema 15).

## No projeto (`projeto/`)

- `domain/` — entidades, a port `Metrica` e as métricas puras (string → float); a port
  `ModeloAvaliado`. Nada de Ollama/LangChain aqui.
- `application/` — o `Avaliador`, que roda o loop e agrega o relatório.
- `infrastructure/` — `OllamaModelo` (o modelo sob avaliação) e o loader do JSONL do tema 13.
- `interfaces/` — CLI que imprime o relatório com `rich`.

Os testes usam um `ModeloFake` (sem Ollama) e exercitam cada métrica.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py projeto/tests/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama + qwen3:0.6b + o JSONL do tema 13
```
