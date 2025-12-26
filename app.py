# app.py
import streamlit as st

st.set_page_config(page_title="EPL Dashboard", layout="wide")
st.title("🎓 EPL — Dashboard de suivi des notes")

st.markdown("""
Bienvenue dans l'application EPL.
Utilise la colonne de navigation (fichiers dans `pages/`) pour accéder :
- Analyse des notes
- Analyse individuelle
- Comparaison S1 vs S2
- Modèle IA
- Analyse par UE
- Espace Administrateur
- Export PDF
""")
st.markdown("© 2024 EPL Dashboard")