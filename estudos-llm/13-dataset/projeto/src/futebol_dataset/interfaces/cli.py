"""CLI: cura o dataset de exemplo e grava o JSONL versionado em data/."""

from __future__ import annotations

from pathlib import Path

from futebol_dataset.application.curar_dataset import CurarDataset
from futebol_dataset.domain.entidades import ExemploDeAvaliacao
from futebol_dataset.infrastructure.repositorio_jsonl import RepositorioJsonl

# .../13-dataset/projeto/src/futebol_dataset/interfaces/cli.py -> .../13-dataset/
_RAIZ_TEMA = Path(__file__).resolve().parents[4]
ARQUIVO_JSONL = _RAIZ_TEMA / "data" / "avaliacao.jsonl"

EXEMPLOS = [
    ExemploDeAvaliacao(
        pergunta="Quem é a maior artilheira da história das Copas do Mundo?",
        resposta_esperada="Marta, do Brasil, com 17 gols.",
        contexto="Marta é a maior artilheira da história das Copas do Mundo com 17 gols.",
        palavras_chave=["Marta", "17"],
        fonte="Marta (footballer) — Wikipedia",
    ),
]


def main() -> None:
    repositorio = RepositorioJsonl(ARQUIVO_JSONL)
    carregados = CurarDataset(repositorio).executar(EXEMPLOS)
    print(f"Dataset salvo em {ARQUIVO_JSONL} ({len(carregados)} exemplo(s)).")


if __name__ == "__main__":
    main()
