import pandas as pd
import os
from pathlib import Path

def load_dataset(file_or_path=None):
    """
    Charge le dataset à partir d'un fichier uploadé (Streamlit) ou d'un chemin local.
    Si aucun argument n'est fourni, tente de charger 'data/dataset_EPL_complet.csv'.
    """
    if file_or_path is None:
        # Default path relative to the app execution context (usually root of epl_dashboard or parent)
        # Assuming the app runs from the parent folder or epl_dashboard folder.
        # We try logical paths.
        possible_paths = [
            "epl_dashboard/dataset_EPL_complet1.csv",
            "dataset_EPL_complet1.csv",
            "data/dataset_EPL_complet.csv",
            "epl_dashboard/data/dataset_EPL_complet.csv",
            "epl_dashboard/dataset_EPL_complet.csv",
            "dataset_EPL_complet.csv"
        ]
        for p in possible_paths:
            if os.path.exists(p):
                file_or_path = p
                break
        
        if file_or_path is None:
            raise FileNotFoundError("Impossible de trouver le dataset par défaut (et 'dataset_EPL_complet1.csv' est manquant).")

    # Determine loading method based on extension
    # If it's a Streamlit UploadedFile, it has a .name attribute
    filename = getattr(file_or_path, "name", str(file_or_path))
    
    if filename.endswith(".xlsx"):
        df = pd.read_excel(file_or_path)
    else:
        # Assume CSV
        df = pd.read_csv(file_or_path)
        
    return df

def save_uploaded_file(uploaded_file, dest_folder="data"):
    """
    Sauvegarde un fichier uploadé par Streamlit dans le dossier de destination.
    Crée le dossier s'il n'existe pas.
    Retourne le chemin complet du fichier sauvegardé.
    """
    if not os.path.exists(dest_folder):
        os.makedirs(dest_folder)
        
    dest_path = os.path.join(dest_folder, uploaded_file.name)
    
    with open(dest_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
        
    return dest_path
