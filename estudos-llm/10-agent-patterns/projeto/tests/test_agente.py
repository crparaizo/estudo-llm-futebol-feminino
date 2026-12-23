"""Testes de ReAct e Reflection com LLM FAKE roteirizado (sem Ollama)."""

from __future__ import annotations

from futebol_agente.application.agente import AgenteComReflexao, AgenteReAct
from futebol_agente.domain.ferramentas_corpus import GolsEmCopas, TitulosCopa
from futebol_agente.domain.ports import (
    ChamadaDeFerramenta,
    Observacao,
    PassoDoAgente,
)


class ModeloDeAgenteFake:
    """1ª rodada: pede as duas tools. 2ª rodada: responde com as observações."""

    def proximo_passo(self, pergunta, observacoes):
        if not observacoes:
            return PassoDoAgente(
                chamadas=(
                    ChamadaDeFerramenta("c1", "gols_em_copas", {"jogadora": "Marta"}),
                    ChamadaDeFerramenta("c2", "titulos_copa", {"selecao": "Brasil"}),
                )
            )
        dados = "; ".join(o.conteudo for o in observacoes)
        return PassoDoAgente(texto=f"rascunho: {dados}")


class CriticoFake:
    def revisar(self, pergunta: str, rascunho: str) -> str:
        return f"Resposta final: {rascunho}"


def test_react_executa_tools_e_responde():
    agente = AgenteReAct(
        modelo=ModeloDeAgenteFake(),
        ferramentas=[TitulosCopa(), GolsEmCopas()],
    )

    resposta = agente.responder("Gols da Marta e títulos do Brasil?")

    assert "17 gols" in resposta
    assert "vice em 2007" in resposta


def test_reflection_envolve_o_rascunho_do_react():
    react = AgenteReAct(
        modelo=ModeloDeAgenteFake(),
        ferramentas=[TitulosCopa(), GolsEmCopas()],
    )
    agente = AgenteComReflexao(react=react, critico=CriticoFake())

    resposta = agente.responder("Gols da Marta e títulos do Brasil?")

    assert resposta.startswith("Resposta final:")
    assert "17 gols" in resposta


def test_react_sem_tool_responde_direto():
    class SemTool:
        def proximo_passo(self, pergunta, observacoes):
            return PassoDoAgente(texto="resposta direta")

    agente = AgenteReAct(modelo=SemTool(), ferramentas=[TitulosCopa()])

    assert agente.responder("oi") == "resposta direta"
