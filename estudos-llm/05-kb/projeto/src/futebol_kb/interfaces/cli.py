"""CLI: monta as dependências, indexa o corpus e busca na KB."""

from __future__ import annotations

import sys

from futebol_kb.application.indexar_e_buscar import BuscarNaKB, IndexarCorpus
from futebol_kb.infrastructure.chroma_repositorio import ChromaRepositorioDeConhecimento
from futebol_kb.infrastructure.config import ParametrosKB
from futebol_kb.infrastructure.corpus_loader import carregar_corpus


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    consulta = " ".join(argv) or "Quantos títulos da Copa América Feminina o Brasil tem?"

    repositorio = ChromaRepositorioDeConhecimento(ParametrosKB())

    IndexarCorpus(repositorio).executar(carregar_corpus())
    trechos = BuscarNaKB(repositorio).executar(consulta, k=2)

    print(f"Consulta: {consulta}\n")
    for i, trecho in enumerate(trechos, start=1):
        texto = trecho.texto.strip().replace("\n", " ")
        print(f"[{i}] {texto[:200]}... (fonte: {trecho.fonte})")


if __name__ == "__main__":
    main()
