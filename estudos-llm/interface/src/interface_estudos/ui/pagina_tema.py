"""Página de um tema: parte didática (resumo + código) e painel interativo."""

from __future__ import annotations

import streamlit as st

from interface_estudos.dominio.tema import Tema
from interface_estudos.execucao.ollama_status import ollama_disponivel
from interface_estudos.execucao.resultado import ResultadoExecucao
from interface_estudos.ui.componentes import (
    aviso_lentidao,
    banner_ollama_indisponivel,
    widget_parametros,
)


def _ler_texto(caminho) -> str:
    """Lê um arquivo de texto do disco; devolve mensagem de erro se falhar."""
    try:
        return caminho.read_text(encoding="utf-8")
    except Exception as exc:  # pragma: no cover - borda de I/O
        return f"_Não foi possível ler `{caminho}`: {exc}_"


def _exibir_resultado(resultado: ResultadoExecucao) -> None:
    """Mostra o ``ResultadoExecucao`` com sucesso/erro, saída e duração."""
    if resultado.ok:
        st.success(f"Execução concluída em {resultado.duracao_s:.1f}s.")
        if resultado.saida:
            st.code(resultado.saida, language="text")
    else:
        st.error(f"Execução falhou em {resultado.duracao_s:.1f}s.")
        if resultado.erro:
            st.code(resultado.erro, language="text")
        if resultado.saida:
            st.code(resultado.saida, language="text")


def render_pagina(tema: Tema) -> None:
    """Renderiza a página completa do tema selecionado."""
    st.title(f"{tema.id} — {tema.titulo}")

    # (a) Parte didática: o resumo em Markdown.
    st.markdown(_ler_texto(tema.caminho_resumo_md))

    # (b) Código do tema, recolhido num expander.
    with st.expander("Ver código (`resumo.py`)"):
        st.code(_ler_texto(tema.caminho_resumo_py), language="python")

    st.divider()
    st.subheader("Painel interativo")

    # (c) Painel de execução.
    if tema.usa_ollama and not ollama_disponivel():
        banner_ollama_indisponivel()
        return

    # Nota sobre parâmetros: temas sem Ollama (07, 13) não têm o que ajustar;
    # temas que usam Ollama mas não expõem parâmetros de geração (ex.: 05).
    if not tema.usa_ollama:
        st.info("Este tema não chama o LLM: não há parâmetros de geração a ajustar.")
    elif not tema.parametros_configuraveis:
        st.info(tema.aviso or "Este tema não expõe parâmetros de geração.")

    parametros = widget_parametros(tema)
    liberado = aviso_lentidao(tema)

    if st.button("Executar tema", key=f"executar_{tema.id}", disabled=not liberado):
        with st.spinner("Executando..."):
            resultado = tema.executor(parametros)
        _exibir_resultado(resultado)
