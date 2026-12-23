# Projeto — Tema 01 (LLM local com cliente cru `ollama`)

Caso de uso **"responder pergunta factual sobre seleções"** em arquitetura hexagonal leve.

## Estrutura

```
src/futebol_llm/
├── domain/          # entidades (Selecao, Jogadora, FatoHistorico) e port GeradorDeTexto
├── application/     # caso de uso ResponderPerguntaFactual
├── infrastructure/  # OllamaChatAdapter (ÚNICO que importa ollama), config, fatos do corpus
└── interfaces/      # CLI
tests/               # adapter fake (roda sem Ollama)
```

O `domain/` não importa `ollama`: o provedor fica isolado em `infrastructure/`.

## Rodar

```bash
py -3.12 -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt

# testes (fake, sem Ollama)
.venv/Scripts/python -m pytest

# execução real (precisa de `ollama serve` + modelo qwen3:0.6b)
.venv/Scripts/python -m futebol_llm.interfaces.cli "Quantos títulos os EUA têm na Copa?"
```

Para a execução real via módulo, defina o `PYTHONPATH` para `src` (o `pytest.ini` já cuida
disso nos testes):

```bash
PYTHONPATH=src .venv/Scripts/python -m futebol_llm.interfaces.cli
```
