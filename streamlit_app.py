from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="행운의 선택 | 사다리 & 룰렛", page_icon="🎲", layout="wide")
html = Path(__file__).with_name("roulette.html").read_text(encoding="utf-8")
components.html(html, height=1500, scrolling=True)
