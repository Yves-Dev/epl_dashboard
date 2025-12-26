import pandas as pd
import numpy as np
from faker import Faker
import random

# ------------------------------------------------------------
# Initialisation
# ------------------------------------------------------------
fake = Faker("fr_FR")
Faker.seed(42)
np.random.seed(42)

# ------------------------------------------------------------
# Données académiques
# ------------------------------------------------------------
filieres_dept = {
    "Génie Informatique": "Sciences et Technologies",
    "Réseaux & Télécommunications": "Sciences et Technologies",
    "Génie Civil": "Sciences et Technologies",
    "Génie Mécanique": "Sciences et Technologies",
    "Statistiques & Économie Appliquée": "Sciences Économiques",
    "Finance & Comptabilité": "Sciences Économiques",
}

ue_matieres = {
    "Algorithmique": ["Structures de données", "Complexité", "Langage C"],
    "Mathématiques": ["Analyse", "Probabilités", "Statistiques"],
    "Économie": ["Microéconomie", "Macroéconomie", "Économétrie"],
    "Réseaux": ["Protocoles TCP/IP", "Architecture réseau", "Sécurité"],
    "Gestion": ["Comptabilité", "Management", "Audit"],
    "Physique": ["Mécanique", "Thermodynamique", "Électricité"]
}

professeurs = [fake.name() for _ in range(25)]
semestres = ["S1", "S2"]
annees_acad = ["2023-2024", "2024-2025"]
credits_possibles = [3, 4, 6]

# ------------------------------------------------------------
# Fonctions de génération des notes
# ------------------------------------------------------------
def note_realiste():
    return round(max(0, min(20, np.random.normal(11, 3))), 2)

def note_rattrapage(note_exam):
    if note_exam >= 10:
        return None
    return round(max(note_exam, np.random.uniform(8, 14)), 2)

# ------------------------------------------------------------
# Génération complète des données
# ------------------------------------------------------------
rows = []
nb_etudiants = 2000  # 👉 augmente si besoin

for student_id in range(1, nb_etudiants + 1):

    nom = fake.name()
    filiere = random.choice(list(filieres_dept.keys()))
    departement = filieres_dept[filiere]

    for annee in annees_acad:
        for semestre in semestres:
            for ue, matieres in ue_matieres.items():
                for matiere in matieres:

                    professeur = random.choice(professeurs)
                    credits = random.choice(credits_possibles)

                    ds = note_realiste()
                    examen = note_realiste()
                    rattrapage = note_rattrapage(examen)

                    note_finale = examen if rattrapage is None else rattrapage
                    validation = "Oui" if note_finale >= 10 else "Non"

                    rows.append({
                        "ID_Etudiant": student_id,
                        "Nom_Etudiant": nom,
                        "Filière": filiere,
                        "Département": departement,
                        "UE": ue,
                        "Matière": matiere,
                        "Professeur": professeur,
                        "Année_Académique": annee,
                        "Semestre": semestre,
                        "Crédits_UE": credits,
                        "Note_DS": ds,
                        "Note_Examen": examen,
                        "Note_Rattrapage": rattrapage,
                        "Note_Finale": round(note_finale, 2),
                        "Validation_UE": validation
                    })

# ------------------------------------------------------------
# Création du DataFrame
# ------------------------------------------------------------
df = pd.DataFrame(rows)

print("Nombre total de lignes :", len(df))

# ------------------------------------------------------------
# Export des fichiers
# ------------------------------------------------------------
df.to_csv("dataset_EPL_complet.csv", index=False, encoding="utf-8")
df.to_excel("dataset_EPL_complet.xlsx", index=False)

print("✅ Fichiers générés avec succès")
