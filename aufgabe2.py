import streamlit as st

st.title("Aufgabe 2 – Session State: Zähler-App")

# FALSCHER ANSATZ:
# Bei jedem Klick wird das ganze Skript neu ausgeführt.
# Deshalb wird die Variable count immer wieder auf 0 gesetzt.
#
# count = 0
# if st.button("Erhöhen"):
#     count += 1
# st.write(f"Zähler: {count}")
#
# Problem: Der Zähler bleibt bei 0 oder 1 stecken.


st.subheader("Korrekter Ansatz mit st.session_state")

if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Zähler erhöhen"):
    st.session_state.count += 1

if st.button("Reset"):
    st.session_state.count = 0

st.write(f"Aktueller Zählerstand: {st.session_state.count}")