"""Testes do grafo de estado com modelo FAKE (sem Ollama).

Verificamos o roteamento condicional: perguntas sobre jogadora caem no nó
'jogadora'; as demais, no nó 'titulos'.
"""

from __future__ import annotations

from futebol_langgraph.application.grafo import montar_grafo


class ModeloFake:
    """Devolve o próprio prompt, para inspecionarmos qual contexto foi usado."""

    def responder(self, prompt: str) -> str:
        return prompt


def test_pergunta_de_titulos_roteia_para_no_titulos():
    app = montar_grafo(ModeloFake())

    estado = app.invoke({"pergunta": "Quantos títulos a Espanha tem?"})

    assert estado["categoria"] == "titulos"
    assert "títulos de Copa do Mundo" in estado["resposta"]


def test_pergunta_de_jogadora_roteia_para_no_jogadora():
    app = montar_grafo(ModeloFake())

    estado = app.invoke({"pergunta": "Quem é a maior artilheira das Copas?"})

    assert estado["categoria"] == "jogadora"
    assert "Marta" in estado["resposta"]
