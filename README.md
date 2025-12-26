# 🎓 EPL Dashboard — Suivi et Analyse des Notes Étudiantes

![Python Badge](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![Streamlit Badge](https://img.shields.io/badge/Streamlit-1.30%2B-FF4B4B?style=for-the-badge&logo=streamlit)
![Scikit-Learn Badge](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn)

## 1. Aperçu du Projet

Le **EPL Dashboard** est une application analytique interactive développée en Python avec **Streamlit**. Elle est conçue pour permettre aux responsables pédagogiques et aux administrateurs de l'École Polytechnique de Lomé (EPL) de suivre, visualiser et prédire les performances académiques des étudiants.

L'application centralise les données de notes (DS, Examens, Rattrapages) et fournit des indicateurs clés (KPIs), des visualisations dynamiques et des modèles d'intelligence artificielle pour anticiper les résultats des étudiants.

---

## 2. Besoins Fonctionnels

L'application couvre les besoins fonctionnels suivants :

### 📥 Gestion des Données
- **Consolidation** : Chargement automatique du dataset principal (`dataset_EPL_complet.csv`).
- **Importation** : Possibilité d'importer des fichiers externes (CSV, Excel) pour des analyses ad-hoc.
- **Génération Web** : Script intégré pour générer des jeux de données synthétiques réalistes à des fins de test.

### 📊 Analyse Exploratoire
- **Vue d'ensemble** : Calcul automatique des moyennes, médianes, écarts-types et taux de validation.
- **Filtrage Dynamique** : Segmentation des données par Filière, Semestre, UE (Unité d'Enseignement) et Professeur.
- **Visualisation** :
  - Histogrammes de distribution des notes.
  - Boxplots pour analyser la dispersion par matière.
  - Heatmaps de corrélation (DS vs Examen vs Note Finale).

### 🤖 Intelligence Artificielle (Prédiction)
- **Modélisation** : Utilisation d'algorithmes de Machine Learning (**Random Forest** & **Régression Linéaire**) pour prédire la note finale.
- **Simulation** : Interface de simulation permettant d'estimer la note finale d'un étudiant en fonction de ses notes partielles (DS, Examen) et du contexte (Crédits, Professeur).
- **Évaluation** : Affichage des métriques de performance du modèle (RMSE, MAE, R²).

### 📄 Reporting & Export
- **Génération de PDF** : Création automatique de rapports PDF résumant les statistiques clés et intégrant les graphiques d'analyse.
- **Export Data** : Export des données filtrées/nettoyées.

---

## 3. Architecture Technique

Le projet repose sur une architecture "Data Science" classique, modulaire et orientée composants.

### 🏗 Architecture logicielle

```mermaid
graph TD
    User([Utilisateur]) -->|Interagit| App[Streamlit App]
    App -->|Charge| Utils[Utils / Loaders]
    Utils -->|Lit| Data[(Fichiers CSV/Excel)]
    App -->|Traite| Pandas[Pandas Engine]
    Pandas -->|Visualise| Plotly[Plotly Charts]
    Pandas -->|Entraîne| ML[Scikit-Learn Models]
    App -->|Exporte| PDF[FPDF / Kaleido]
```

### 🛠 Stack Technologique

| Composant | Technologie | Usage |
| :--- | :--- | :--- |
| **Langage** | Python 3.x | Back-end logic |
| **Frontend** | Streamlit | Interface utilisateur interactive |
| **Data Manipulation** | Pandas, NumPy | Nettoyage, agrégation et calculs scientifiques |
| **Visualisation** | Plotly Express | Graphiques interactifs |
| **Machine Learning** | Scikit-learn | Régression et prédictions (Random Forest, Linear Regression) |
| **Génération de Données** | Faker | Création de données de test anonymisées |
| **Reporting** | FPDF, Kaleido | Génération de rapports PDF et export d'images statiques |

---

## 4. Installation et Configuration

Suivez ces instructions pour déployer l'application localement.

### Prérequis
- Python 3.9 ou supérieur installé.

### Installation

1. **Cloner le projet** (ou extraire l'archive) :
   ```bash
   git clone https://github.com/Yves-Dev/epl_dashboard
   cd epl_dashboard
   ```

2. **Créer un environnement virtuel** (recommandé) :
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. **Installer les dépendances** :
   *Note : Si le fichier `requirements.txt` est vide, installez manuellement les bibliothèques suivantes :*
   ```bash
   pip install streamlit pandas numpy plotly scikit-learn faker openpyxl fpdf kaleido
   ```

4. **Lancer l'application** :
   Assurez-vous d'être à la racine du dossier contenant `app.py`.
   ```bash
   streamlit run app.py
   ```

L'application sera accessible via votre navigateur à l'adresse : `http://localhost:8501`.

---

## 5. Méthodologie d'Analyse des Données

Le projet adopte une approche rigoureuse pour l'analyse des résultats académiques.

### 🔍 Métriques Statistiques
Nous utilisons des indicateurs standards pour évaluer la performance :
- **Moyenne & Médiane** : Pour évaluer le niveau global et la tendance centrale.
- **Écart-type** : Pour mesurer l'homogénéité de la classe (une valeur élevée indique de fortes disparités).
- **Taux de validation** : Pourcentage d'étudiants ayant obtenu une note $\ge 10/20$.

### 🧠 Méthodologie Machine Learning
Le module de prédiction (`4_Modele_IA_Prediction.py`) suit ce pipeline :

1. **Feature Engineering** :
   - Variables explicatives ($X$) : Note de DS, Note d'Examen, Crédits UE.
   - Encodage :
     - *Professeur* : encodé par fréquence (Frequency Encoding) pour capturer l'effet "sévérité" de l'enseignant.
     - *Filière* : encodé en One-Hot Encoding.
   - Variable cible ($y$) : Note Finale.

2. **Modélisation** :
   - **RandomForestRegressor** : Capable de capturer des non-linéarités complexes.
   - **LinearRegression** : Fournit une baseline interprétable.

3. **Validation** :
   - Split Train/Test (par défaut 80/20).
   - Métriques : RMSE (Root Mean Squared Error) pour pénaliser les fortes erreurs de prédiction.

---

**Auteurs** : DJANGBIGOU YOBE YVES  
*Projet Académique — Python Avancé — M1 EPL*
