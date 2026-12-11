import streamlit as st
from sttm.ui import cached_entities

st.title("STTMHub")
st.caption("Choose the entity you are working for")

st.markdown(
    """
    <style>
    [data-testid="stColumn"] {
        flex: 0 0 260px !important;
        width: 260px !important;
        min-width: 260px !important;
        max-width: 260px !important;
    }

    [data-testid="stColumn"] [data-testid="stVerticalBlockBorderWrapper"] {
        width: 260px;
        height: 150px;
        overflow: hidden;
    }

    [data-testid="stHorizontalBlock"] {
        flex-wrap: wrap;
        justify-content: flex-start;
    }

    [data-testid="stButton"] button[kind="primary"] {
        position: relative;
        width: 92px;
        height: 36px;
        min-height: 36px;
        padding: 0 16px;
        border: 1px solid rgba(255, 255, 255, 0.12);
        border-radius: 6px;
        background: linear-gradient(135deg, #111827 0%, #1d4ed8 115%);
        background-size: 180% 180%;
        color: #ffffff;
        font-size: 13px;
        font-weight: 600;
        letter-spacing: 0;
        box-shadow: 0 5px 14px rgba(37, 99, 235, 0.18);
        overflow: hidden;
        transition: background-position 220ms ease,
                    border-color 120ms ease,
                    box-shadow 180ms ease,
                    transform 120ms ease;
    }

    [data-testid="stButton"] button[kind="primary"]::before {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(115deg,
                    transparent 15%,
                    rgba(255, 255, 255, 0.16) 50%,
                    transparent 85%);
        transform: translateX(-110%);
        transition: transform 350ms ease;
    }

    [data-testid="stButton"] button[kind="primary"]:hover {
        border-color: rgba(147, 197, 253, 0.55);
        background-position: 100% 50%;
        box-shadow: 0 7px 18px rgba(37, 99, 235, 0.28);
        transform: translateY(-1px);
    }

    [data-testid="stButton"] button[kind="primary"]:hover::before {
        transform: translateX(110%);
    }

    [data-testid="stButton"] button[kind="primary"]:active {
        box-shadow: 0 3px 8px rgba(37, 99, 235, 0.18);
        transform: translateY(0);
    }

    [data-testid="stButton"] button[kind="primary"]:focus-visible {
        outline: 2px solid #7d8793;
        outline-offset: 2px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

entities =  cached_entities()

if not entities:
    st.warning("No entities")
    st.stop()
    

COLS_PER_ROW = 2

for start in range(0, len(entities), COLS_PER_ROW):
    cols = st.columns(COLS_PER_ROW)
    for col, entity in zip(cols, entities[start : start + COLS_PER_ROW]):
        with col.container(border=True, height=150):
            st.subheader(entity.name)
            if st.button("Open", key=f"open_{entity.key}", use_container_width=False, type="primary"):
                st.session_state["entity"] = entity.key
                st.session_state.pop("team", None)
                st.switch_page("pages/display.py")