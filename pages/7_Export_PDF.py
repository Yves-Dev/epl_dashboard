# pages/7_📄_Export_PDF.py
import streamlit as st
from utils import load_dataset
import pandas as pd
import plotly.express as px
from fpdf import FPDF
import tempfile
from pathlib import Path

st.set_page_config(page_title="Export PDF", layout="wide")
st.title("📄 Export automatique de rapport PDF")

try:
    df = load_dataset()
except Exception as e:
    st.error(f"Erreur chargement dataset: {e}")
    st.stop()

# filtres
filiere = st.selectbox("Filière (optionnel)", options=["Toutes"] + sorted(df["Filière"].unique()))
ue = st.selectbox("UE (optionnel)", options=["Toutes"] + sorted(df["UE"].unique()))

dff = df.copy()
if filiere != "Toutes":
    dff = dff[dff["Filière"]==filiere]
if ue != "Toutes":
    dff = dff[dff["UE"]==ue]

# KPI
moy = dff["Note_Finale"].mean()
med = dff["Note_Finale"].median()
std = dff["Note_Finale"].std()
taux = (dff["Validation_UE"]=="Oui").mean()*100

st.markdown(f"**Moyenne**: {moy:.2f} — **Médiane**: {med:.2f} — **Écart-type**: {std:.2f} — **Taux validation**: {taux:.1f}%")

# Graphique sauvegardé en PNG via un tmpfile
fig = px.histogram(dff, x="Note_Finale", nbins=25, title="Distribution des notes")
with tempfile.TemporaryDirectory() as tmpdir:
    img_path = Path(tmpdir)/"hist.png"
    import sys
    try:
        fig.write_image(str(img_path), scale=2)
    except ValueError as e:
        st.error(f"Erreur d'exportation d'image (Kaleido): {e}")
        st.error(f"Python Executable: {sys.executable}")
        st.info("Astuce : Vérifiez que 'kaleido' est bien installé dans cet environnement.")
        try:
            import kaleido
            st.write(f"Kaleido version importée: {kaleido.__version__}")
            st.write(f"Kaleido path: {kaleido.__file__}")
        except ImportError:
            st.error("Impossible d'importer le module 'kaleido'.")
        st.stop()

    # Création du PDF
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    pdf.set_font("Arial", size=14)
    pdf.cell(0, 10, "Rapport: Notes EPL", ln=True)
    pdf.ln(5)
    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 7, f"Filtres: Filière={filiere}, UE={ue}")
    pdf.ln(3)
    pdf.multi_cell(0, 7, f"Moyenne: {moy:.2f}    Médiane: {med:.2f}    Ecart-type: {std:.2f}    Taux validation: {taux:.1f}%")
    pdf.ln(8)
    # Ajouter image (graph)
    pdf.image(str(img_path), w=170)
    # Sauvegarder pdf dans un fichier temporaire
    out_path = Path(tmpdir)/"rapport_EPL.pdf"
    pdf.output(str(out_path))
    # Lire et proposer le téléchargement
    with open(out_path, "rb") as fh:
        st.download_button("⬇️ Télécharger le rapport PDF", fh, file_name=f"rapport_EPL_{filiere}_{ue}.pdf")
