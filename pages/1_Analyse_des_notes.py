import streamlit as st
from utils import load_dataset
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(
    page_title="Analyse des notes - EPL",
    layout="wide"
)

# -------------------------------------------------------------------
# 📥 1. Import des données
# -------------------------------------------------------------------
st.title("📊 Tableau de bord d’analyse des notes - EPL")

uploaded = st.file_uploader("Importer un fichier CSV ou Excel des notes EPL", type=["csv", "xlsx"])
if uploaded:
    df = load_dataset(uploaded)
    st.success("Fichier chargé avec succès !")
else:
    try:
        df = load_dataset()
        st.info("Chargement du dataset par défaut (dataset_EPL_complet1.csv).")
    except Exception as e:
        st.warning("Aucun dataset trouvé par défaut. Veuillez en importer un.")
        st.stop()

    # -------------------------------------------------------------------
    # 🔍 2. Filtres dynamiques
    # -------------------------------------------------------------------
    st.sidebar.header("🎛️ Filtres d’analyse")

    filiere = st.sidebar.multiselect("Filière", df["Filière"].unique(), default=df["Filière"].unique())
    semestre = st.sidebar.multiselect("Semestre", df["Semestre"].unique(), default=df["Semestre"].unique())
    ue = st.sidebar.multiselect("UE", df["UE"].unique(), default=df["UE"].unique())
    prof = st.sidebar.multiselect("Professeur", df["Professeur"].unique(), default=df["Professeur"].unique())

    dff = df[
        (df["Filière"].isin(filiere))
        & (df["Semestre"].isin(semestre))
        & (df["UE"].isin(ue))
        & (df["Professeur"].isin(prof))
    ]

    # -------------------------------------------------------------------
    # 📌 3. KPI principaux
    # -------------------------------------------------------------------
    st.subheader("📈 Indicateurs clés")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Moyenne générale", round(dff["Note_Finale"].mean(), 2))
    col2.metric("Médiane", round(dff["Note_Finale"].median(), 2))
    col3.metric("Écart-type", round(dff["Note_Finale"].std(), 2))
    col4.metric("Taux de réussite", f"{(dff['Validation_UE'].eq('Oui').mean()*100):.1f}%")
    col5.metric("Meilleure note", dff["Note_Finale"].max())

    # -------------------------------------------------------------------
    # 📊 4. Histogramme des notes
    # -------------------------------------------------------------------
    st.subheader("📊 Histogramme des notes")

    fig_hist = px.histogram(
        dff, 
        x="Note_Finale",
        nbins=20,
        title="Distribution des notes",
        marginal="rug"
    )
    st.plotly_chart(fig_hist, use_container_width=True)

    # -------------------------------------------------------------------
    # 🎯 5. Boxplot pour visualiser les dispersions
    # -------------------------------------------------------------------
    st.subheader("🎯 Boxplot par UE")

    fig_box = px.box(
        dff, 
        x="UE", 
        y="Note_Finale",
        color="UE",
        title="Distribution des notes par UE"
    )
    st.plotly_chart(fig_box, use_container_width=True)

    # -------------------------------------------------------------------
    # 📈 6. Moyenne par filière
    # -------------------------------------------------------------------
    st.subheader("📈 Moyenne par filière")

    moy_filiere = dff.groupby("Filière")["Note_Finale"].mean().reset_index()

    fig_bar_filiere = px.bar(
        moy_filiere,
        x="Filière", y="Note_Finale", 
        color="Filière",
        title="Moyenne générale par filière"
    )
    st.plotly_chart(fig_bar_filiere, use_container_width=True)

    # -------------------------------------------------------------------
    # 👨‍🏫 7. Performance par professeur
    # -------------------------------------------------------------------
    st.subheader("👨‍🏫 Performance moyenne par professeur")

    moy_prof = dff.groupby("Professeur")["Note_Finale"].mean().reset_index()

    fig_prof = px.bar(
        moy_prof,
        x="Professeur", y="Note_Finale",
        title="Notes moyennes par enseignant",
        color="Professeur"
    )
    st.plotly_chart(fig_prof, use_container_width=True)

    # -------------------------------------------------------------------
    # 🔥 8. Heatmap de corrélation
    # -------------------------------------------------------------------
    st.subheader("🔥 Corrélation entre DS, Examen, Rattrapage, Note finale")

    corr = dff[["Note_DS", "Note_Examen", "Note_Finale"]].corr()

    fig_corr = px.imshow(
        corr, 
        text_auto=True, 
        title="Matrice de corrélation"
    )
    st.plotly_chart(fig_corr, use_container_width=True)

    # -------------------------------------------------------------------
    # 🧮 9. Tableau final filtré
    # -------------------------------------------------------------------
    st.subheader("📄 Données filtrées")

    st.dataframe(dff, use_container_width=True)


