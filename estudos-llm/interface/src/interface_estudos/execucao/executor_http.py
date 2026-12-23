"""Executor HTTP: sobe o backend FastAPI do tema 12 e chama seus endpoints.

O tema 12 (BFA) expõe ``app = FastAPI()`` servido por uvicorn. Aqui subimos esse
app num subprocesso, numa porta livre, esperamos ele responder, chamamos os
endpoints (ex.: POST /perguntar, GET /selecoes) e SEMPRE encerramos o processo no
``finally`` — mesmo que o Ollama esteja fora.
"""

from __future__ import annotations

import socket
import subprocess
import sys
import time
from pathlib import Path

import httpx

from interface_estudos.execucao.resultado import ResultadoExecucao


def _porta_livre() -> int:
    """Pede ao SO uma porta TCP livre no loopback."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def _python_do_tema(dir_tema: Path) -> str:
    venv_python = dir_tema / ".venv" / "Scripts" / "python.exe"
    return str(venv_python) if venv_python.exists() else sys.executable


def _aguardar_no_ar(base_url: str, processo: subprocess.Popen, prazo_s: float) -> bool:
    """Faz polling até o servidor responder ou o prazo/processo acabar."""
    limite = time.perf_counter() + prazo_s
    while time.perf_counter() < limite:
        if processo.poll() is not None:
            return False  # o processo morreu antes de subir.
        try:
            httpx.get(f"{base_url}/selecoes", timeout=1.0)
            return True
        except Exception:
            time.sleep(0.3)
    return False


def executar_http_bfa(
    dir_tema: Path, chamadas: list[dict], timeout: float = 60
) -> ResultadoExecucao:
    """Sobe o ``resumo:app`` do tema 12 e executa uma lista de chamadas HTTP.

    Cada item de ``chamadas`` é um dict como
    ``{"metodo": "POST", "rota": "/perguntar", "json": {"pergunta": "..."}}`` ou
    ``{"metodo": "GET", "rota": "/selecoes"}``. Devolve a saída coletada; encerra o
    subprocesso no ``finally``. Erros (inclusive Ollama fora) viram ``ok=False``.
    """
    dir_tema = Path(dir_tema)
    porta = _porta_livre()
    base_url = f"http://127.0.0.1:{porta}"
    comando = [
        _python_do_tema(dir_tema),
        "-m",
        "uvicorn",
        "resumo:app",
        "--host",
        "127.0.0.1",
        "--port",
        str(porta),
    ]
    inicio = time.perf_counter()
    processo: subprocess.Popen | None = None
    try:
        processo = subprocess.Popen(
            comando,
            cwd=str(dir_tema),
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        if not _aguardar_no_ar(base_url, processo, prazo_s=min(timeout, 30)):
            return ResultadoExecucao(
                ok=False,
                erro="O backend do tema 12 não respondeu a tempo.",
                duracao_s=time.perf_counter() - inicio,
            )

        linhas: list[str] = []
        with httpx.Client(base_url=base_url, timeout=timeout) as cliente:
            for chamada in chamadas:
                metodo = chamada.get("metodo", "GET").upper()
                rota = chamada["rota"]
                corpo = chamada.get("json")
                resposta = cliente.request(metodo, rota, json=corpo)
                resposta.raise_for_status()
                linhas.append(f"{metodo} {rota} -> {resposta.text}")
        return ResultadoExecucao(
            ok=True, saida="\n".join(linhas), duracao_s=time.perf_counter() - inicio
        )
    except Exception as erro:
        return ResultadoExecucao(
            ok=False,
            erro=f"Falha ao chamar o backend do tema 12: {erro}",
            duracao_s=time.perf_counter() - inicio,
        )
    finally:
        if processo is not None and processo.poll() is None:
            processo.terminate()
            try:
                processo.wait(timeout=5)
            except subprocess.TimeoutExpired:
                processo.kill()
