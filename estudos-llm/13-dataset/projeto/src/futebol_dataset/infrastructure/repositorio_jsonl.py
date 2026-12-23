"""Adapter da port `RepositorioDeDataset` que persiste em JSONL.

Único módulo que conhece o formato em disco (um objeto JSON por linha, UTF-8).
A validação de cada linha é feita com pydantic ao carregar.
"""

from __future__ import annotations

from pathlib import Path

from pydantic import ValidationError

from futebol_dataset.domain.entidades import ExemploDeAvaliacao


class RepositorioJsonl:
    """Implementa `RepositorioDeDataset` lendo/gravando um arquivo JSONL."""

    def __init__(self, caminho: Path):
        self._caminho = caminho

    def salvar(self, exemplos: list[ExemploDeAvaliacao]) -> None:
        self._caminho.parent.mkdir(parents=True, exist_ok=True)
        linhas = [ex.model_dump_json() for ex in exemplos]
        self._caminho.write_text("\n".join(linhas) + "\n", encoding="utf-8")

    def carregar(self) -> list[ExemploDeAvaliacao]:
        exemplos: list[ExemploDeAvaliacao] = []
        with self._caminho.open(encoding="utf-8") as arquivo:
            for numero, linha in enumerate(arquivo, start=1):
                linha = linha.strip()
                if not linha:
                    continue
                try:
                    exemplos.append(ExemploDeAvaliacao.model_validate_json(linha))
                except ValidationError as erro:
                    raise ValueError(f"Linha {numero} do JSONL inválida: {erro}") from erro
        return exemplos
