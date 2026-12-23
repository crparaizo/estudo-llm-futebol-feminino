"""CLI: roda a avaliação do modelo sobre o dataset e imprime o relatório com rich."""

from __future__ import annotations

from rich.console import Console
from rich.table import Table

from futebol_avaliacao.application.avaliador import Avaliador
from futebol_avaliacao.domain.metricas import (
    CoberturaDeChaves,
    ExactMatch,
    SubstringMatch,
)
from futebol_avaliacao.infrastructure.dataset_loader import carregar_dataset
from futebol_avaliacao.infrastructure.ollama_modelo import OllamaModelo


def main() -> None:
    console = Console()
    dataset = carregar_dataset()

    metricas = [ExactMatch(), SubstringMatch(), CoberturaDeChaves()]
    relatorio = Avaliador(OllamaModelo(), metricas).avaliar(dataset)

    tabela = Table(title="Avaliação offline — qwen3:0.6b")
    tabela.add_column("Pergunta", overflow="fold")
    for m in metricas:
        tabela.add_column(m.nome, justify="right")

    for pergunta, resultados in relatorio.por_exemplo:
        tabela.add_row(pergunta, *[f"{r.valor:.0%}" for r in resultados])

    console.print(tabela)
    resumo = "  ".join(f"{nome}={valor:.0%}" for nome, valor in relatorio.medias.items())
    console.print(f"\n[bold]Médias:[/bold] {resumo}")


if __name__ == "__main__":
    main()
