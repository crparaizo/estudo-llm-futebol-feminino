# Tema 15 — LLM como juiz (LLM-as-judge)

## Por que usar um LLM como juiz

As métricas determinísticas (tema 14) não entendem paráfrase: "EUA" ≠ "Estados Unidos"
para um `exact_match`. Quando a qualidade é **semântica**, usamos outro LLM — maior — como
**juiz**, que lê a resposta e o gabarito e atribui uma nota.

```
pergunta ──▶ modelo avaliado (qwen3:0.6b) ──▶ resposta
                                                  │
rubrica + gabarito + resposta ──▶ modelo JUIZ (qwen3:4b) ──▶ Veredito{nota 0-10, justificativa}
```

## A rubrica

A **rubrica** é o critério escrito no prompt do juiz. Fixar a escala (0 = incorreta,
5 = parcial, 10 = igual ao gabarito) e mandar "ignorar estilo, avaliar só o conteúdo"
reduz a subjetividade e torna as notas comparáveis entre exemplos.

## Saída estruturada

O juiz usa `with_structured_output(Veredito)` (padrão do tema 03): a resposta já chega como
um objeto `Veredito{nota, justificativa}` validado por pydantic (`nota` entre 0 e 10), fácil
de agregar numa média. Sem isso, teríamos que extrair a nota de texto livre.

## Escolha do modelo juiz

O juiz deve ser **mais capaz que o avaliado** e, idealmente, **distinto** dele:

- Um juiz maior (qwen3:4b) julga melhor um modelo menor (qwen3:0.6b).
- Usar o mesmo modelo para responder e julgar causa **auto-preferência** (o modelo tende a
  aprovar o próprio estilo). No projeto, cada papel tem a sua `ParametrosModelo`, garantindo
  modelos separados.

## Vieses conhecidos do juiz

- **Verbosidade**: juízes tendem a dar nota maior a respostas longas.
- **Posição**: em comparações A vs B, a ordem influencia.
- **Auto-preferência**: favorece o próprio estilo/modelo.
- **Leniência**: sem rubrica, tende a notas altas.

Mitigações aqui: rubrica explícita, `temperature=0` e juiz distinto do avaliado. O juiz
não substitui a verificação humana em casos críticos.

## No projeto (`projeto/`)

- `domain/` — `CasoDeJulgamento`, `Veredito` e as ports `Juiz`/`ModeloAvaliado` (sem LLM).
- `application/` — `JulgarRespostas` orquestra: avaliado responde, juiz julga.
- `infrastructure/` — `OllamaJuiz` (saída estruturada) e `OllamaModeloAvaliado`, ambos
  parametrizados por modelo via `ParametrosModelo`.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py projeto/tests/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # precisa de Ollama + qwen3:0.6b + qwen3:4b
```
