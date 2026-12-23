"""Resultado padronizado de qualquer execução de tema."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ResultadoExecucao:
    """Saída de um executor.

    - ``ok``: ``True`` se a execução terminou sem erro;
    - ``saida``: stdout/texto capturado da execução;
    - ``erro``: mensagem de erro (vazia quando ``ok``);
    - ``duracao_s``: duração medida em segundos.
    """

    ok: bool
    saida: str = ""
    erro: str = ""
    duracao_s: float = 0.0
