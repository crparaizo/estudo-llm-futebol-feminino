"""Caso de uso Avaliador: roda o loop de avaliação sobre o dataset.

Para cada exemplo, obtém a resposta do modelo (port `ModeloAvaliado`), aplica cada
métrica (port `Metrica`) e agrega um `RelatorioAvaliacao`. Não conhece Ollama nem
rich: só as ports do domínio e as entidades.
"""

from __future__ import annotations

from futebol_avaliacao.domain.entidades import (
    ExemploAvaliado,
    RelatorioAvaliacao,
    ResultadoMetrica,
)
from futebol_avaliacao.domain.ports import Metrica, ModeloAvaliado


class Avaliador:
    """Orquestra a avaliação do modelo contra o dataset com as métricas dadas."""

    def __init__(self, modelo: ModeloAvaliado, metricas: list[Metrica]):
        self._modelo = modelo
        self._metricas = metricas

    def avaliar(self, dataset: list[dict]) -> RelatorioAvaliacao:
        por_exemplo: list[tuple[str, list[ResultadoMetrica]]] = []
        somas: dict[str, float] = {m.nome: 0.0 for m in self._metricas}

        for item in dataset:
            exemplo = ExemploAvaliado(
                pergunta=item["pergunta"],
                resposta_esperada=item["resposta_esperada"],
                resposta_modelo=self._modelo.responder(item["pergunta"]),
                palavras_chave=tuple(item.get("palavras_chave", [])),
            )
            resultados = [
                ResultadoMetrica(m.nome, m.pontuar(exemplo)) for m in self._metricas
            ]
            for r in resultados:
                somas[r.nome] += r.valor
            por_exemplo.append((exemplo.pergunta, resultados))

        n = len(dataset) or 1
        medias = {nome: soma / n for nome, soma in somas.items()}
        return RelatorioAvaliacao(por_exemplo=por_exemplo, medias=medias)
