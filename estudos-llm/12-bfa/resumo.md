# Tema 12 — BFA (Backend for Agents)

## O que é um Backend for Agents

Um **BFA** é a camada de **backend HTTP** que expõe um agente de LLM para o mundo: recebe
requisições (de um app, de outro serviço, de um front-end), chama o agente/LLM por dentro e
devolve uma resposta serializada (JSON). É o invólucro de serviço em volta do agente.

Pense no padrão web **BFF** (Backend for Frontend), adaptado para servir **agentes**: ele
cuida de contrato de API, validação de entrada/saída, serialização, autenticação,
timeouts e versionamento, enquanto o agente cuida do raciocínio.

## BFA não é "agent patterns"

Confusão comum (por isso o alerta explícito):

| | Tema 10 — Agent Patterns | Tema 12 — BFA |
|---|---|---|
| Pergunta que responde | *como o agente raciocina* (ReAct, reflection) | *como expor o agente por HTTP* |
| Camada | aplicação/domínio (lógica) | interface/infra (serviço web) |
| Artefato | um laço de decisão | um servidor FastAPI com endpoints |

O BFA **usa** um agente; ele não é um padrão de raciocínio.

## Endpoints

- `POST /perguntar` — corpo JSON `{"pergunta": "..."}`; o backend chama o agente e devolve
  `{"resposta": "...", "selecao_citada": "..."}`.
- `GET /selecoes` — lista as seleções conhecidas no corpus (dados, sem LLM).

A entrada e a saída são modelos **Pydantic**: o FastAPI valida o corpo da requisição e
serializa a resposta em JSON automaticamente.

## Serialização

O cliente fala JSON; o agente fala objetos Python. O BFA fica no meio: converte o JSON de
entrada em um comando para o agente e o resultado do agente de volta em JSON. Modelos
Pydantic (`PerguntaIn`, `RespostaOut`) tornam esse contrato explícito e validado.

## No projeto (`projeto/`)

- **interfaces/** — a API FastAPI (rotas, modelos de request/response).
- **application/** — o caso de uso `ResponderPergunta`, que orquestra o agente.
- **infrastructure/** — o agente/LLM concreto (ChatOllama) atrás de uma port, e os dados do
  corpus.

Porque o caso de uso depende de uma **port de agente**, dá para testar a API inteira com um
agente **fake**, usando o `TestClient` do FastAPI (httpx por baixo), sem subir o Ollama.

## Como rodar e validar

```bash
py -3.12 -m py_compile resumo.py projeto/src/**/*.py
cd projeto && .venv/Scripts/python -m pytest            # TestClient + agente fake

# Subir o servidor de verdade (requer ollama serve + qwen3:0.6b):
.venv/Scripts/python resumo.py                          # uvicorn em http://127.0.0.1:8000
# depois, em outro terminal:
#   curl -X POST localhost:8000/perguntar -H "content-type: application/json" -d "{\"pergunta\":\"Títulos da Espanha?\"}"
#   curl localhost:8000/selecoes
```
