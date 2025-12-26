from scipy.stats import ttest_ind
import pandas as pd
import numpy as np

def t_test_notes(s1, s2):
    stat, p = ttest_ind(s1, s2, equal_var=False)
    return stat, p

def student_summary(df_student):
    """
    Calcule des statistiques résumées pour un étudiant (ou un subset de notes).
    Retourne un DataFrame avec une seule ligne.
    """
    stats = {
        "Moyenne_Finale": df_student["Note_Finale"].mean(),
        "Mediane": df_student["Note_Finale"].median(),
        "Ecart_type": df_student["Note_Finale"].std(),
        "Taux_Validation": (df_student["Validation_UE"] == "Oui").mean()
    }
    return pd.DataFrame([stats])
