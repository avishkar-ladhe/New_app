import streamlit as st
from sttm.ui import cached_entities

entities = cached_entities()

selected_entity_key = st.session_state.get("entity")

entity = next((e for e in entities if e.key == selected_entity_key), None)

if entity is None:
    st.warning("No entity")
    if st.button("Back to Home"):
        st.switch_page("home.py")
    st.stop()

if st.button("Back to Home"):
    st.switch_page("pages/home.py")

st.title(entity.name)

if not entity.teams:
    st.info("No teams")
    st.stop()
    
team_names = [team.name for team in entity.teams]
selected_team_name = st.selectbox("Choose the data product you are working on..", options=team_names)

selected_team = next(t for t in entity.teams if t.name == selected_team_name)
st.session_state["team"] = selected_team.key