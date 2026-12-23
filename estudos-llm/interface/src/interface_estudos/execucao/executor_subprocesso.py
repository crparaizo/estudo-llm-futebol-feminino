"""Executor por SUBPROCESSO: roda o ``resumo.py`` do tema num processo separado.

Usado pelo tema 07 (MCP), cujo ``resumo.py`` já auto-spawna um servidor stdio via
``sys.executable`` — rodar como script (e não por import) respeita esse desenho.
"""

from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path

from interface_estudos.execucao.resultado import ResultadoExecucao


def _python_do_tema(dir_tema: Path) -> str:
    """Python do venv do tema se existir; senão o interpretador atual (3.12)."""
    venv_python = dir_tema / ".venv" / "Scripts" / "python.exe"
    if venv_python.exists():
        return str(venv_python)
    return sys.executable


def executar_subprocesso(
    dir_tema: Path, args: list[str] | None = None, timeout: float = 120
) -> ResultadoExecucao:
    """Roda ``<dir_tema>/resumo.py`` em subprocesso e captura stdout/stderr.

    Cai para ``sys.executable`` quando o tema não tem ``.venv`` próprio. Trata
    timeout e erros (ex.: ``resumo.py`` ausente) devolvendo ``ok=False`` — nunca
    lança.
    """
    dir_tema = Path(dir_tema)
    args = args or []
    python = _python_do_tema(dir_tema)
    comando = [python, str(dir_tema / "resumo.py"), *args]
    inicio = time.perf_counter()
    try:
        concluido = subprocess.run(
            comando,
            cwd=str(dir_tema),
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        duracao = time.perf_counter() - inicio
        ok = concluido.returncode == 0
        return ResultadoExecucao(
            ok=ok,
            saida=concluido.stdout,
            erro="" if ok else (concluido.stderr or f"código de saída {concluido.returncode}"),
            duracao_s=duracao,
        )
    except subprocess.TimeoutExpired:
        return ResultadoExecucao(
            ok=False,
            erro=f"Tempo esgotado após {timeout}s.",
            duracao_s=time.perf_counter() - inicio,
        )
    except Exception as erro:
        return ResultadoExecucao(
            ok=False,
            erro=f"Falha ao iniciar o subprocesso: {erro}",
            duracao_s=time.perf_counter() - inicio,
        )
