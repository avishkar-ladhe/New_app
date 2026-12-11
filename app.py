import os as _diag_os
import sys as _diag_sys

_diag_dir = _diag_os.path.dirname(_diag_os.path.abspath(__file__))
if _diag_dir not in _diag_sys.path:
    _diag_sys.path.insert(0,_diag_dir)

import streamlit as st

st.set_page_config(page_title="MyHUB", layout="wide")

st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');

    html,
    body,
    [class*="st-"] {
        font-family: "DM Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }

    h1, h2, h3, h4, h5, h6,
    p, label, button, input, textarea, select {
        font-family: "DM Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

home = st.Page("pages/home.py", title="Domains", default=True)
sttm_pg = st.Page("pages/display.py", title="HUB")

pg = st.navigation([home, sttm_pg]).run()