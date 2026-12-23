"""Executor por IMPORT DIRETO: roda o tema no mesmo processo.

Estratégia padrão (temas 01-06, 08-11, 13-16): carrega o ``resumo.py`` do tema e
chama um callable adaptado, capturando stdout/stderr e medindo a duração. Qualquer
exceção vira ``ResultadoExecucao(ok=False, erro=...)``.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
import time
import traceback
from pathlib import Path
from types import ModuleType
from typing import Callable

from interface_estudos.execucao.resultado import ResultadoExecucao


def carregar_modulo_resumo(caminho_py: Path) -> ModuleType:
    """Carrega o ``resumo.py`` de um tema como módulo, por caminho de arquivo.

    Usa ``importlib.util.spec_from_file_location`` para não depender do tema estar
    no ``sys.path``. O nome do módulo deriva da pasta do tema para evitar colisões.
    """
    caminho_py = Path(caminho_py)
    nome_modulo = f"resumo_{caminho_py.parent.name}".replace("-", "_")
    spec = importlib.util.spec_from_file_location(nome_modulo, caminho_py)
    if spec is None or spec.loader is None:
        raise ImportError(f"Não foi possível carregar o módulo de {caminho_py}")
    modulo = importlib.util.module_from_spec(spec)
    # Registra em sys.modules ANTES de exec: alguns resumo.py (ex.: tema 01) definem
    # @dataclass com `from __future__ import annotations`, e o decorador resolve as
    # anotações via sys.modules[cls.__module__] já na definição. Sem isto, carregar o
    # módulo lançaria AttributeError.
    sys.modules[nome_modulo] = modulo
    spec.loader.exec_module(modulo)
    return modulo


def executar_import(callable_adaptado: Callable[[], object]) -> ResultadoExecucao:
    """Executa ``callable_adaptado`` capturando stdout/stderr e medindo a duração.

    O callable é a função já adaptada pelo módulo de registro do tema (ela reusa as
    funções do ``resumo.py`` do tema). O que ele imprime vira ``saida``; se retornar
    uma string, ela é anexada à saída. Exceções viram ``ok=False``.
    """
    buffer = io.StringIO()
    inicio = time.perf_counter()
    try:
        with contextlib.redirect_stdout(buffer), contextlib.redirect_stderr(buffer):
            retorno = callable_adaptado()
        duracao = time.perf_counter() - inicio
        saida = buffer.getvalue()
        if isinstance(retorno, str) and retorno:
            saida = f"{saida}{retorno}" if saida else retorno
        return ResultadoExecucao(ok=True, saida=saida, duracao_s=duracao)
    except Exception:
        duracao = time.perf_counter() - inicio
        return ResultadoExecucao(
            ok=False,
            saida=buffer.getvalue(),
            erro=traceback.format_exc(),
            duracao_s=duracao,
        )
