"""Componentes Streamlit reutilizáveis da interface.

Esta camada é só a borda visual: lê o registro e o status do Ollama da FEAT-001
e monta widgets. Não importa ``ollama``/``langchain`` nem chama o LLM.
"""

from __future__ import annotations

import streamlit as st

from interface_estudos.dominio.parametros import ParametrosLLM
from interface_estudos.dominio.tema import Tema
from interface_estudos.execucao.ollama_status import modelos_instalados

# Modelos conhecidos do estudo, usados como fallback quando o Ollama está fora
# ou não respondeu a lista de /api/tags.
MODELOS_CONHECIDOS = ["qwen3:0.6b", "qwen3:1.7b", "llama3.2:3b", "qwen3:4b"]


def widget_parametros(tema: Tema) -> ParametrosLLM:
    """Renderiza os controles de ``ParametrosLLM`` que o tema permite ajustar.

    Respeita ``tema.parametros_configuraveis``: só mostra os campos listados.
    Campos não expostos ficam no valor padrão de ``ParametrosLLM``. Devolve o
    ``ParametrosLLM`` montado a partir dos valores escolhidos.
    """
    padrao = ParametrosLLM()
    configuraveis = tema.parametros_configuraveis
    valores: dict = {}

    if "modelo" in configuraveis:
        opcoes = modelos_instalados() or MODELOS_CONHECIDOS
        # Garante que o modelo padrão apareça mesmo que não esteja instalado.
        if padrao.modelo not in opcoes:
            opcoes = [padrao.modelo, *opcoes]
        indice = opcoes.index(padrao.modelo) if padrao.modelo in opcoes else 0
        valores["modelo"] = st.selectbox(
            "Modelo", opcoes, index=indice, key=f"modelo_{tema.id}"
        )

    if "temperature" in configuraveis:
        valores["temperature"] = st.slider(
            "Temperatura",
            min_value=0.0,
            max_value=1.0,
            value=padrao.temperature,
            step=0.05,
            key=f"temperature_{tema.id}",
        )

    if "top_p" in configuraveis:
        valores["top_p"] = st.slider(
            "top_p",
            min_value=0.0,
            max_value=1.0,
            value=padrao.top_p,
            step=0.05,
            key=f"top_p_{tema.id}",
        )

    if "num_ctx" in configuraveis:
        valores["num_ctx"] = st.number_input(
            "num_ctx (tokens de contexto)",
            min_value=256,
            max_value=32768,
            value=padrao.num_ctx,
            step=256,
            key=f"num_ctx_{tema.id}",
        )

    if "num_predict" in configuraveis:
        valores["num_predict"] = st.number_input(
            "num_predict (máximo de tokens gerados)",
            min_value=16,
            max_value=8192,
            value=padrao.num_predict,
            step=16,
            key=f"num_predict_{tema.id}",
        )

    return ParametrosLLM(**valores)


def banner_ollama_indisponivel() -> None:
    """Mostra um aviso claro de que o Ollama local não está respondendo."""
    st.warning(
        "⚠️ Ollama offline. O serviço local não respondeu em "
        "http://127.0.0.1:11434. Inicie o Ollama (`ollama serve`) e baixe os "
        "modelos do estudo para executar este tema ao vivo. A explicação e o "
        "código continuam visíveis abaixo."
    )


def aviso_lentidao(tema: Tema) -> bool:
    """Para temas lentos, exibe o aviso e exige confirmação.

    Devolve ``True`` quando a execução está liberada: ``True`` imediato para
    temas rápidos; para temas lentos, só quando a usuária marca o checkbox.
    """
    if not tema.lento:
        return True

    st.warning(
        tema.aviso
        or "⏳ Execução LENTA: este tema pode levar mais de 15 minutos."
    )
    return st.checkbox(
        "Entendo que pode levar mais de 15 minutos e quero executar mesmo assim.",
        key=f"confirma_lento_{tema.id}",
    )
