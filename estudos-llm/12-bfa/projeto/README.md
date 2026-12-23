# Projeto — Tema 12 (BFA)

Backend HTTP que **expõe** um agente de LLM. A **API FastAPI** fica em `interfaces/`; o caso
de uso `ResponderPergunta` em `application/`; o agente (ChatOllama) e o corpus em
`infrastructure/`, atrás das ports `Agente` e `RepositorioDeSelecoes`.

> Não é "agent patterns" (tema 10): aqui está o *serviço web*, não o raciocínio do agente.

Como o caso de uso depende de uma **port de agente**, a API inteira é testável com um agente
**fake** via `TestClient` (httpx), sem Ollama.

## Estrutura

```
src/futebol_bfa/
├── domain/          # ports Agente, RepositorioDeSelecoes (não importa fastapi/langchain)
├── application/     # ResponderPergunta (injeta contexto + chama o agente)
├── infrastructure/  # adapter ChatOllama, repositório do corpus, config
└── interfaces/      # api.py (rotas + modelos Pydantic + DI) e app.py (agente real p/ uvicorn)
tests/               # TestClient + agente fake: 200 em POST /perguntar e GET /selecoes
```

- `POST /perguntar` — `{"pergunta": "..."}` → `{"resposta": "..."}`
- `GET /selecoes` — lista as seleções do corpus

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python -m pytest

# servidor real (requer ollama serve + qwen3:0.6b):
PYTHONPATH=src .venv/Scripts/uvicorn futebol_bfa.interfaces.app:app --host 127.0.0.1 --port 8000
```
