"""CLI: monta as dependências e extrai a ficha de um texto."""

from __future__ import annotations

import sys

from futebol_extracao.application.extrair_ficha_jogadora import ExtrairFichaJogadora
from futebol_extracao.infrastructure.config import ParametrosLLM
from futebol_extracao.infrastructure.ollama_extrator_adapter import OllamaExtratorAdapter

_TEXTO_PADRAO = (
    "Marta joga pela seleção do Brasil e é a maior artilheira da história das "
    "Copas do Mundo, com 17 gols."
)


def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    texto = " ".join(argv) or _TEXTO_PADRAO

    caso_de_uso = ExtrairFichaJogadora(OllamaExtratorAdapter(ParametrosLLM()))
    ficha = caso_de_uso.executar(texto)

    print(f"Nome: {ficha.nome}")
    print(f"Seleção: {ficha.selecao}")
    print(f"Gols em Copas: {ficha.gols_copa}")


if __name__ == "__main__":
    main()
