# Tema 10 — Padrões de agente (ReAct e Reflection)

> Este tema trata de **como um agente raciocina** usando um LLM. Não confundir com o
> tema 12 (BFA — Backend for Agents), que é a camada HTTP que *expõe* um agente.

## ReAct (Reasoning + Acting)

ReAct intercala **raciocínio** e **ação** num laço:

```
Pensamento -> Ação (chamar tool) -> Observação (resultado) -> Pensamento -> ... -> Resposta
```

O modelo pensa em voz alta, decide usar uma tool, lê o resultado (observação) e repete até
ter informação suficiente para responder. É o padrão por trás da maioria dos agentes com
ferramentas: em vez de responder de cabeça, o agente **busca** os dados e raciocina sobre
eles.

No exemplo, as tools consultam o corpus (títulos e artilheiras). O agente decide qual tool
chamar, observa o resultado e só então responde.

## Reflection (reflexão / autocrítica)

Reflection adiciona um passo em que o agente **critica a própria resposta** e a revisa:

```
Rascunho -> Crítica (o que está errado/faltando?) -> Resposta revisada
```

Serve para pegar erros, lacunas e alucinações antes de entregar. Custa pelo menos uma
chamada extra de LLM, mas melhora a qualidade em tarefas que admitem revisão (redação,
raciocínio em vários passos, código).

## Quando usar cada um

| Padrão | Resolve | Custo |
|---|---|---|
| **ReAct** | o modelo não tem o dado; precisa buscar/agir | 1+ chamadas por ação |
| **Reflection** | a 1ª resposta costuma ter erros corrigíveis | ao menos 1 chamada extra |
| **ReAct + Reflection** | buscar dados E revisar a síntese | mais caro, mais robusto |

Comece simples: só responda. Adicione ReAct quando faltar informação; adicione Reflection
quando a qualidade da síntese importar.

## No projeto (`projeto/`)

- **application/** — a *política* do agente: o laço ReAct e o passo de Reflection, escritos
  contra ports. Não sabe que o LLM é Ollama.
- **domain/** — as tools (consultas ao corpus) e os contratos (ports). Puro.
- **infrastructure/** — o adapter do LLM (ChatOllama).

Como a política depende só de ports, dá para testar ReAct e Reflection com um LLM fake
roteirizado, sem Ollama.

## Como validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py
cd projeto && .venv/Scripts/python -m pytest
.venv/Scripts/python resumo.py   # requer ollama serve + qwen3:0.6b
```
