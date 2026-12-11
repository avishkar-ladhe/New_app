from __future__ import annotations
import streamlit as st
from sttm.config import Entity, load_entities

@st.cache_data(ttl=60)
def cached_entities() -> list[Entity]:
    return load_entities()