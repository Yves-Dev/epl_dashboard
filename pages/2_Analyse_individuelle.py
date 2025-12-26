# pages/1_Analyse_Individuelle.py
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils import load_dataset, student_summary


st.set_page_config(page_title="Analyse individuelle", layout="wide")

st.title("🔎 Analyse individuelle d'un étudiant")

uploaded = st.file_uploader("Importer dataset (CSV/XLSX)", type=["csv", "xlsx"])
if uploaded:
    df = load_dataset(uploaded)
else:
    try:
        df = load_dataset()
        st.info("Chargement du dataset par défaut (dataset_EPL_complet1.csv).")
    except Exception as e:
        st.warning("Charge le dataset pour démarrer (ex: dataset_EPL_complet1.csv).")
        st.stop()

# Choix étudiant
students = df[["ID_Etudiant", "Nom_Etudiant"]].drop_duplicates().sort_values(["ID_Etudiant"])
choice = st.selectbox("Choisir un étudiant (ID - Nom)", students.apply(lambda r: f"{r.ID_Etudiant} - {r.Nom_Etudiant}", axis=1).tolist())

student_id = int(choice.split(" - ")[0])
df_s = df[df["ID_Etudiant"] == student_id].copy()

st.subheader(f"Profil : {df_s.iloc[0]['Nom_Etudiant']} (ID {student_id})")
col1, col2 = st.columns([2,1])

with col1:
    st.write("Filière :", df_s.iloc[0]["Filière"])
    st.write("Département :", df_s.iloc[0]["Département"])
    st.write("Année académique(s) présentes :", df_s["Année_Académique"].unique())

# Evolution des notes par semestre / UE
st.subheader("Évolution des notes par UE / semestre")
# moyenne par UE et semestre
evo = df_s.groupby(["Année_Académique","Semestre","UE"]).agg(Moyenne_UE=("Note_Finale","mean")).reset_index()
fig = px.line(evo, x="Semestre", y="Moyenne_UE", color="UE", markers=True, title="Évolution moyenne par UE (par semestre)")
st.plotly_chart(fig, use_container_width=True)

# Radar chart : distribution des moyennes par UE (normées)
st.subheader("Radar chart — Profil disciplinaire")
moy_ue = df_s.groupby("UE")["Note_Finale"].mean().reset_index()
# For radar we need closed polygon
categories = moy_ue["UE"].tolist()
values = moy_ue["Note_Finale"].tolist()
if len(values) >= 3:
    fig_rad = go.Figure()
    fig_rad.add_trace(go.Scatterpolar(
        r = values + [values[0]],
        theta = categories + [categories[0]],
        fill='toself',
        name = df_s.iloc[0]["Nom_Etudiant"]
    ))
    fig_rad.update_layout(polar=dict(radialaxis=dict(visible=True, range=[0,20])), showlegend=False, title="Radar des moyennes par UE")
    st.plotly_chart(fig_rad, use_container_width=True)
else:
    st.info("Pas assez d'UE (>=3) pour un radar : montre au moins 3 UE pour cet étudiant.")

# Table avec notes détaillées et validation
st.subheader("Notes détaillées (UE, matière, DS, examen, rattrapage, finale, validation)")
st.dataframe(df_s[["Année_Académique","Semestre","UE","Matière","Crédits_UE","Note_DS","Note_Examen","Note_Rattrapage","Note_Finale","Validation_UE"]].sort_values(["Année_Académique","Semestre","UE"]), use_container_width=True)

# KPI individuels
st.subheader("KPI individuels")
summary = student_summary(df_s).iloc[0]
c1, c2, c3, c4 = st.columns(4)
c1.metric("Moyenne finale", round(summary["Moyenne_Finale"],2))
c2.metric("Médiane", round(summary["Mediane"],2))
c3.metric("Écart-type", round(summary["Ecart_type"],2) if not pd.isna(summary["Ecart_type"]) else "N/A")
c4.metric("Taux de validation (UE)", f"{round(summary['Taux_Validation']*100,1)}%")
