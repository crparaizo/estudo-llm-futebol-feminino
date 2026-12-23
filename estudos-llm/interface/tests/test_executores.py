"""Testes dos executores (import e subprocesso), sem chamar o Ollama."""

from __future__ import annotations

from pathlib import Path

from interface_estudos.execucao.executor_import import (
    carregar_modulo_resumo,
    executar_import,
)
from interface_estudos.execucao.executor_subprocesso import executar_subprocesso

RESUMO_FAKE_OK = '''
def main():
    print("ola do tema fake")
'''

RESUMO_FAKE_ERRO = '''
def main():
    raise RuntimeError("falha proposital")
'''


def _escrever_resumo(tmp_path: Path, conteudo: str) -> Path:
    destino = tmp_path / "tema-fake"
    destino.mkdir()
    arquivo = destino / "resumo.py"
    arquivo.write_text(conteudo, encoding="utf-8")
    return arquivo


def test_executar_import_captura_saida(tmp_path):
    resumo = _escrever_resumo(tmp_path, RESUMO_FAKE_OK)

    def _rodar():
        carregar_modulo_resumo(resumo).main()

    resultado = executar_import(_rodar)
    assert resultado.ok is True
    assert "ola do tema fake" in resultado.saida
    assert resultado.erro == ""
    assert resultado.duracao_s >= 0.0


def test_executar_import_trata_excecao(tmp_path):
    resumo = _escrever_resumo(tmp_path, RESUMO_FAKE_ERRO)

    def _rodar():
        carregar_modulo_resumo(resumo).main()

    resultado = executar_import(_rodar)
    assert resultado.ok is False
    assert "falha proposital" in resultado.erro


def test_subprocesso_sem_resumo_nao_lanca(tmp_path):
    # Pasta sem resumo.py e sem venv: deve devolver ok=False, nunca lançar.
    resultado = executar_subprocesso(tmp_path, timeout=10)
    assert resultado.ok is False
    assert resultado.erro


def test_subprocesso_respeita_timeout(tmp_path):
    destino = tmp_path / "tema-lento"
    destino.mkdir()
    (destino / "resumo.py").write_text(
        "import time\ntime.sleep(5)\n", encoding="utf-8"
    )
    resultado = executar_subprocesso(destino, timeout=0.5)
    assert resultado.ok is False
    assert "esgotado" in resultado.erro.lower()
