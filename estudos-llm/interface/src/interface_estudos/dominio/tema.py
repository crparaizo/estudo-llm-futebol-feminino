"""Descrição de um tema do estudo, do ponto de vista da interface."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Callable, Literal

from interface_estudos.dominio.parametros import ParametrosLLM

if TYPE_CHECKING:  # evita ciclo de import em runtime; só para type checkers.
    from interface_estudos.execucao.resultado import ResultadoExecucao


@dataclass
class Tema:
    """Metadados e executor de um dos 16 temas.

    - ``id``: identificador curto (ex.: ``"01"``);
    - ``titulo``: título legível do tema;
    - ``caminho_resumo_md`` / ``caminho_resumo_py``: arquivos do tema no disco;
    - ``estrategia``: como o tema é executado pela interface;
    - ``executor``: função que recebe ``ParametrosLLM`` e devolve ``ResultadoExecucao``;
    - ``parametros_configuraveis``: campos de ``ParametrosLLM`` que a UI deve expor;
    - ``lento``: tema demorado (ex.: tema 15, juiz qwen3:4b);
    - ``usa_ollama``: ``False`` para temas que não chamam o Ollama (ex.: tema 13);
    - ``aviso``: mensagem opcional a exibir antes de executar.
    """

    id: str
    titulo: str
    caminho_resumo_md: Path
    caminho_resumo_py: Path
    estrategia: Literal["import", "subprocesso", "http"]
    executor: Callable[[ParametrosLLM], "ResultadoExecucao"]
    parametros_configuraveis: list[str] = field(default_factory=list)
    lento: bool = False
    usa_ollama: bool = True
    aviso: str | None = None
