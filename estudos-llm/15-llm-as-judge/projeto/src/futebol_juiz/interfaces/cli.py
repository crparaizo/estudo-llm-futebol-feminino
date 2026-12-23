"""CLI: o modelo avaliado responde e o juiz maior emite o veredito."""

from __future__ import annotations

from futebol_juiz.application.julgar_respostas import JulgarRespostas
from futebol_juiz.infrastructure.config import ParametrosJulgamento
from futebol_juiz.infrastructure.dataset_loader import carregar_exemplos
from futebol_juiz.infrastructure.ollama_juiz import OllamaJuiz, OllamaModeloAvaliado


def main() -> None:
    params = ParametrosJulgamento()
    print(f"Avaliado: {params.avaliado.modelo}  |  Juiz: {params.juiz.modelo}\n")

    avaliado = OllamaModeloAvaliado(params.avaliado)
    juiz = OllamaJuiz(params.juiz)
    resultados = JulgarRespostas(avaliado, juiz).executar(carregar_exemplos())

    soma = 0
    for i, (pergunta, resposta, veredito) in enumerate(resultados, start=1):
        soma += veredito.nota
        print(f"[{i}] {pergunta}")
        print(f"    resposta: {resposta.strip()[:120]}")
        print(f"    nota: {veredito.nota}/10 — {veredito.justificativa}")

    print(f"\nNota média do juiz: {soma / len(resultados):.1f}/10")


if __name__ == "__main__":
    main()
