"""Ports do domínio para o tool-calling.

Modelamos duas abstrações:

- `Ferramenta`: uma tool consultável pelo seu nome (ex.: consulta de títulos).
  O domínio conhece a INTERFACE da tool; a implementação (que lê o corpus) fica
  em infrastructure/.
- `ModeloComFerramentas`: o LLM capaz de pedir tools. Devolve um `PassoDoModelo`
  contendo chamadas de tool e/ou um texto final.

O domínio NUNCA importa ollama/langchain: só define estes contratos.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class ChamadaDeFerramenta:
    """Uma solicitação do modelo para executar uma tool."""

    id: str
    nome: str
    argumentos: dict


@dataclass(frozen=True)
class PassoDoModelo:
    """Resultado de uma rodada do modelo: tools a chamar e/ou texto final."""

    texto: str = ""
    chamadas: tuple[ChamadaDeFerramenta, ...] = field(default_factory=tuple)

    @property
    def pediu_ferramenta(self) -> bool:
        return bool(self.chamadas)


@dataclass(frozen=True)
class ResultadoDeFerramenta:
    """Resultado produzido pela execução de uma tool."""

    chamada_id: str
    conteudo: str


class Ferramenta(Protocol):
    """Uma tool identificada por nome e executável com argumentos."""

    @property
    def nome(self) -> str:
        ...

    def executar(self, argumentos: dict) -> str:
        ...


class ModeloComFerramentas(Protocol):
    """LLM que pode pedir tools e, depois, produzir a resposta final."""

    def proximo_passo(
        self,
        pergunta: str,
        resultados: tuple[ResultadoDeFerramenta, ...],
    ) -> PassoDoModelo:
        """Dada a pergunta e os resultados de tools já executadas, decide o próximo passo."""
        ...
