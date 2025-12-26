# pages/6_📥_Administrateur.py
import streamlit as st
from utils import load_dataset, save_uploaded_file
import os

st.set_page_config(page_title="Admin", layout="wide")
st.title("🔐 Espace Administrateur")

# Authentification simple
def login():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False

    if not st.session_state.logged_in:
        st.subheader("Connexion")
        username = st.text_input("Nom d'utilisateur")
        password = st.text_input("Mot de passe", type="password")
        if st.button("Se connecter"):
            cred = st.secrets.get("credentials", {})
            if cred and username == cred.get("username") and password == cred.get("password"):
                st.session_state.logged_in = True
                st.success("Authentification réussie")
            else:
                st.error("Identifiants incorrects")
    return st.session_state.logged_in

if not login():
    st.stop()

# Si connecté -> affichage des outils d'admin
st.subheader("Gestion des datasets")

uploaded = st.file_uploader("Importer un dataset (CSV ou XLSX) pour remplacer/ajouter", type=["csv","xlsx"])
if uploaded:
    save_path = save_uploaded_file(uploaded, dest_folder="data")
    st.success(f"Fichier sauvegardé: {save_path}")
    st.write("Aperçu des données importées:")
    df_new = load_dataset(save_path)
    st.dataframe(df_new.head(20), use_container_width=True)

# Liste des fichiers disponibles
st.write("Fichiers présents dans `data/` :")
from pathlib import Path
for f in Path("data").glob("*"):
    st.write(f.name)
    if st.button(f"Télécharger {f.name}"):
        with open(f, "rb") as fh:
            st.download_button(f"Télécharger {f.name}", fh, file_name=f.name)
