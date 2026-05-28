import streamlit as st

st.title("Meine erste Streamlit-App")

# Streamlit führt das ganze Skript bei jeder Interaktion mit einem Widget neu aus.
# Zum Beispiel passiert ein Rerun, wenn der Text geändert oder der Slider bewegt wird.

name = st.text_input("Wie heißt du?")
alter = st.slider("Wie alt bist du?", 10, 100, 18)

if name:
    st.success(f"Hallo {name}! Du bist {alter} Jahre alt.")
else:
    st.info("Bitte gib deinen Namen ein.")