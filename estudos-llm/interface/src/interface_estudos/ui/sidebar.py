"""Barra lateral: escolha do tema entre os 16 do registro."""

from __future__ import annotations

import streamlit as st

from interface_estudos.dominio.tema import Tema
from interface_estudos.registro.registro_temas import TEMAS


def render_sidebar() -> Tema:
    """Renderiza a lista dos 16 temas na sidebar e devolve o tema escolhido."""
    with st.sidebar:
        st.header("Temas do estudo")
        tema = st.radio(
            "Escolha um tema",
            options=TEMAS,
            format_func=lambda t: f"{t.id} — {t.titulo}",
            key="tema_selecionado",
        )
    return tema
