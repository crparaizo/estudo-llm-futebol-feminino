"""Interface Streamlit agregada sobre os 16 temas do repositório estudos-llm.

Este pacote segue a arquitetura hexagonal leve do repo:

- ``dominio``  — tipos sem dependência de UI nem de LLM (Tema, ParametrosLLM);
- ``execucao`` — executores (import/subprocesso/http) e status do Ollama;
- ``registro`` — um módulo de adaptação por tema e a lista TEMAS;
- ``ui``       — a borda Streamlit (vem na FEAT-002).

O núcleo (domínio/execução/registro) NÃO importa Streamlit.
"""
