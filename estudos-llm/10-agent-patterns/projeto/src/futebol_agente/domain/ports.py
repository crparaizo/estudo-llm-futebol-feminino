"""Ports do domínio para os padrões de agente.

- `Ferramenta`: uma tool identificada por nome e executável.
- `PassoDoAgente`: o que o LLM decidiu numa rodada (tools a chamar e/ou texto).
- `ModeloDeAgente`: o LLM que decide o próximo passo do ReAct.
- `ModeloCritico`: o LLM que critica/revisa uma resposta (Reflection).

O domínio NUNCA importa langchain/langgraph/ollama.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class ChamadaDeFerramenta:
    """Pedido do modelo para executar uma tool."""

    id: str
    nome: str
    argumentos: dict


@dataclass(frozen=True)
class Observacao:
    """Resultado de executar uma tool, devolvido ao modelo."""

    chamada_id: str
    conteudo: str


@dataclass(frozen=True)
class PassoDoAgente:
    """Uma rodada do ReAct: ações pedidas e/ou a resposta final."""

    texto: str = ""
    chamadas: tuple[ChamadaDeFerramenta, ...] = field(default_factory=tuple)

    @property
    def pediu_ferramenta(self) -> bool:
        return bool(self.chamadas)


class Ferramenta(Protocol):
    """Uma tool executável, identificada por nome."""

    @property
    def nome(self) -> str:
        ...

    def executar(self, argumentos: dict) -> str:
        ...


class ModeloDeAgente(Protocol):
    """LLM que decide o próximo passo do ReAct a partir das observações."""

    def proximo_passo(
        self, pergunta: str, observacoes: tuple[Observacao, ...]
    ) -> PassoDoAgente:
        ...


class ModeloCritico(Protocol):
    """LLM que critica uma resposta rascunho e devolve a versão revisada."""

    def revisar(self, pergunta: str, rascunho: str) -> str:
        ...
