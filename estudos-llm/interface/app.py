"""App Streamlit da interface agregada dos 16 temas do estudo.

Execute com::

    cd estudos-llm/interface
    .venv/Scripts/python -m streamlit run app.py

O app é só a borda: escolhe um tema na sidebar e delega a renderização à
camada ``ui/``, que consome o registro e os executores do pacote
``interface_estudos``. Não há lógica de LLM aqui.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Garante que ``src/`` esteja no sys.path para achar o pacote interface_estudos
# ao rodar via ``streamlit run app.py`` (sem depender de PYTHONPATH).
_SRC = Path(__file__).resolve().parent / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

import streamlit as st  # noqa: E402  (precisa vir após ajustar o sys.path)

from interface_estudos.ui.pagina_tema import render_pagina  # noqa: E402
from interface_estudos.ui.sidebar import render_sidebar  # noqa: E402


def main() -> None:
    st.set_page_config(
        page_title="Estudos LLM — Futebol Feminino",
        page_icon="⚽",
        layout="wide",
    )
    tema = render_sidebar()
    render_pagina(tema)


if __name__ == "__main__":
    main()
