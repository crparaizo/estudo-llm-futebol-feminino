"""Testes do status do Ollama, simulando httpx (sem Ollama real)."""

from __future__ import annotations

import httpx

from interface_estudos.execucao import ollama_status


class _RespostaFake:
    def __init__(self, dados: dict):
        self._dados = dados

    def raise_for_status(self) -> None:
        return None

    def json(self) -> dict:
        return self._dados


def test_ollama_disponivel_no_ar(monkeypatch):
    def _get_ok(url, timeout):
        return _RespostaFake({"models": []})

    monkeypatch.setattr(ollama_status.httpx, "get", _get_ok)
    assert ollama_status.ollama_disponivel() is True


def test_ollama_disponivel_fora(monkeypatch):
    def _get_erro(url, timeout):
        raise httpx.ConnectError("conexão recusada")

    monkeypatch.setattr(ollama_status.httpx, "get", _get_erro)
    assert ollama_status.ollama_disponivel() is False


def test_modelos_instalados_lista(monkeypatch):
    def _get_ok(url, timeout):
        return _RespostaFake(
            {"models": [{"name": "qwen3:0.6b"}, {"name": "nomic-embed-text"}]}
        )

    monkeypatch.setattr(ollama_status.httpx, "get", _get_ok)
    assert ollama_status.modelos_instalados() == ["qwen3:0.6b", "nomic-embed-text"]


def test_modelos_instalados_fora_devolve_vazio(monkeypatch):
    def _get_erro(url, timeout):
        raise httpx.ConnectError("conexão recusada")

    monkeypatch.setattr(ollama_status.httpx, "get", _get_erro)
    assert ollama_status.modelos_instalados() == []
