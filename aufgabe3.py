import streamlit as st
import pandas as pd

st.title("Aufgabe 3 – Mini-Dashboard mit Layout und Caching")

@st.cache_data
def lade_daten():
    return pd.read_csv("verkaufsdaten.csv")

df = lade_daten()

st.write("Dieses Dashboard zeigt fiktive Verkaufsdaten nach Monat und Kategorie.")

kategorie = st.selectbox(
    "Kategorie auswählen:",
    ["Alle"] + sorted(df["Kategorie"].unique())
)

if kategorie == "Alle":
    gefilterte_daten = df
else:
    gefilterte_daten = df[df["Kategorie"] == kategorie]

gesamtumsatz = gefilterte_daten["Umsatz"].sum()
durchschnitt = gefilterte_daten["Umsatz"].mean()
max_umsatz = gefilterte_daten["Umsatz"].max()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Gesamtumsatz", f"{gesamtumsatz:.2f} €")

with col2:
    st.metric("Durchschnitt", f"{durchschnitt:.2f} €")

with col3:
    st.metric("Maximaler Umsatz", f"{max_umsatz:.2f} €")

st.subheader("Gefilterte Daten")
st.dataframe(gefilterte_daten, use_container_width=True)

st.subheader("Umsatz-Diagramm")
st.bar_chart(gefilterte_daten, x="Monat", y="Umsatz")