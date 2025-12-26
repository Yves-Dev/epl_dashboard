# pages/5_📚_Analyse_par_UE.py
import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_dataset


st.set_page_config(page_title="Analyse par UE", layout="wide")
st.title("📚 Analyse par UE")

# Chargement dataset (admin a déjà uploadé dans /data)
try:
    df = load_dataset()
except Exception as e:
    st.error(f"Erreur chargement dataset: {e}")
    st.stop()

# Filtres
filiere = st.multiselect("Filière", options=sorted(df["Filière"].unique()), default=sorted(df["Filière"].unique()))
semestre = st.multiselect("Semestre", options=sorted(df["Semestre"].unique()), default=sorted(df["Semestre"].unique()))
ues = st.multiselect("UE (facultatif)", options=sorted(df["UE"].unique()), default=sorted(df["UE"].unique()))

dff = df[(df["Filière"].isin(filiere)) & (df["Semestre"].isin(semestre)) & (df["UE"].isin(ues))]

st.markdown("### KPI par UE")
kpi = dff.groupby("UE").agg(
    Moyenne=("Note_Finale", "mean"),
    Mediane=("Note_Finale", "median"),
    EcartType=("Note_Finale", "std"),
    TauxValidation=("Validation_UE", lambda x: (x=="Oui").mean())
).reset_index().sort_values("Moyenne", ascending=False)

st.dataframe(kpi, use_container_width=True)

# Histogramme global (interactive)
st.markdown("### Distribution des notes (globale ou par UE)")
fig = px.histogram(dff, x="Note_Finale", nbins=25, color="UE", title="Distribution des notes par UE", marginal="rug")
st.plotly_chart(fig, use_container_width=True)

# Boxplot par UE
st.markdown("### Boxplot par UE")
fig_box = px.box(dff, x="UE", y="Note_Finale", color="UE", title="Boxplot par UE")
st.plotly_chart(fig_box, use_container_width=True)

# Tableau top 10 matières UE par moyenne
st.markdown("### Top 10 UE par moyenne")
st.dataframe(kpi[["UE","Moyenne","TauxValidation"]].head(10), use_container_width=True)

# Heatmap moyenne UE vs Filière
pivot = dff.pivot_table(index="UE", columns="Filière", values="Note_Finale", aggfunc="mean").fillna(0)
st.markdown("### Heatmap : moyenne UE vs Filière")
fig_heat = px.imshow(pivot, text_auto=".2f", aspect="auto", title="Moyenne UE vs Filière")
st.plotly_chart(fig_heat, use_container_width=True)
