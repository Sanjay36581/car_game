from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(
    page_title="Sancar Racing",
    page_icon="🏁",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
    [data-testid="stHeader"], [data-testid="stToolbar"], footer {display: none;}
    .stApp {
        background:
            radial-gradient(ellipse at 50% 0%, #142840 0, transparent 48%),
            #070b12;
    }
    .block-container {
        max-width: 1280px;
        padding: 1.25rem 1rem 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

game_html = Path(__file__).with_name("game.html").read_text(encoding="utf-8")
components.html(game_html, height=890, scrolling=False)
