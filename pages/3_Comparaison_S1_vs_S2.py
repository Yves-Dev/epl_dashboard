# pages/2_Comparaison_S1_vs_S2.py
import streamlit as st
import pandas as pd
import plotly.express as px
from utils import load_dataset
from scipy import stats
import numpy as np

st.set_page_config(page_title="Comparaison S1 vs S2", layout="wide")
st.title("📅 Comparaison S1 vs S2 — Statistiques & Tests")

uploaded = st.file_uploader("Importer dataset (CSV/XLSX)", type=["csv", "xlsx"], key="comp")
if uploaded:
    df = load_dataset(uploaded)
else:
    try:
        df = load_dataset()
        st.info("Chargement du dataset par défaut (dataset_EPL_complet1.csv).")
    except Exception as e:
        st.warning("Charge le dataset pour démarrer.")
        st.stop()

# Filtrage filière / UE
filieres = st.multiselect("Filière (facultatif)", df["Filière"].unique(), default=df["Filière"].unique())
ues = st.multiselect("UE (facultatif)", df["UE"].unique(), default=df["UE"].unique())

dff = df[(df["Filière"].isin(filieres)) & (df["UE"].isin(ues))]

# Agrégation : moyenne note finale par étudiant par semestre
# On construit deux groupes: S1 vs S2 (par année académique sélectionnée)
annee = st.selectbox("Année académique", sorted(df["Année_Académique"].unique()), index=0)
sub = dff[dff["Année_Académique"] == annee]

# calcul des moyennes par étudiant dans S1 et S2
m1 = sub[sub["Semestre"]=="S1"].groupby("ID_Etudiant")["Note_Finale"].mean().dropna()
m2 = sub[sub["Semestre"]=="S2"].groupby("ID_Etudiant")["Note_Finale"].mean().dropna()

st.subheader("Statistiques descriptives S1 / S2")
stats_df = pd.DataFrame({
    "S1_mean": [m1.mean()],
    "S1_std": [m1.std()],
    "S1_n": [m1.count()],
    "S2_mean": [m2.mean()],
    "S2_std": [m2.std()],
    "S2_n": [m2.count()]
}).T
st.dataframe(stats_df, use_container_width=True)

# Bar chart comparisons (moyenne / UE or overall)
st.subheader("Moyenne par filière (S1 vs S2)")
agg = sub.groupby(["Semestre","Filière"])["Note_Finale"].mean().reset_index()
fig = px.bar(agg, x="Filière", y="Note_Finale", color="Semestre", barmode="group", title=f"Moyennes S1 vs S2 ({annee})")
st.plotly_chart(fig, use_container_width=True)

# T-test indépendant (groupes différents d'étudiants)
st.subheader("Test statistique — t-test indépendant (S1 vs S2)")
# We check assumptions lightly: sample sizes
if len(m1) < 5 or len(m2) < 5:
    st.warning("Taille d'échantillon faible pour un t-test fiable (moins de 5 dans l'un des groupes).")
else:
    # test de normalité (Shapiro) could be added, but on grandes tailles t-test robuste
    tstat, pvalue = stats.ttest_ind(m1, m2, equal_var=False, nan_policy='omit')
    st.write(f"t-statistic = {tstat:.3f} — p-value = {pvalue:.4f}")
    alpha = 0.05
    if pvalue < alpha:
        st.success(f"Différence statistiquement significative (p < {alpha}) entre S1 et S2 ({annee}).")
    else:
        st.info(f"Aucune différence significative détectée (p >= {alpha}).")

# Distribution overlay
st.subheader("Densités / Distributions (S1 vs S2)")
if not m1.empty and not m2.empty:
    plot_df = pd.concat([
        pd.DataFrame({"Note": m1, "Semestre":"S1"}),
        pd.DataFrame({"Note": m2, "Semestre":"S2"})
    ]).reset_index(drop=True)
    fig_kde = px.histogram(plot_df, x="Note", color="Semestre", nbins=30, barmode="overlay", marginal="rug", histnorm='density', opacity=0.6)
    st.plotly_chart(fig_kde, use_container_width=True)
else:
    st.info("Pas assez de données S1 ou S2 pour afficher la distribution.")
