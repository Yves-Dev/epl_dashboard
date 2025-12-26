# pages/3_Analyse_avancee_modele.py
import streamlit as st
import pandas as pd
import numpy as np
from utils import load_dataset
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import plotly.express as px

st.set_page_config(page_title="Analyse avancée / ML", layout="wide")
st.title("🧠 Analyse avancée — Modèles de régression pour prédiction de performance")

uploaded = st.file_uploader("Importer dataset (CSV/XLSX)", type=["csv", "xlsx"], key="ml")
if uploaded:
    df = load_dataset(uploaded)
else:
    try:
        df = load_dataset()
        st.info("Chargement du dataset par défaut (dataset_EPL_complet1.csv).")
    except Exception as e:
        st.warning("Charge le dataset pour démarrer.")
        st.stop()

# Feature engineering minimale
st.sidebar.header("Options features / modèle")
use_prof_enc = st.sidebar.checkbox("Encoder Professeur (count)", value=True)
model_choice = st.sidebar.selectbox("Modèle", ["RandomForest", "LinearRegression"])
test_size = st.sidebar.slider("Taille du test", 0.1, 0.4, 0.2, 0.05)
random_state = 42

# Construction dataset pour prédiction de Note_Finale
# On modélise Note_Finale d'une ligne (UE) à partir de Note_DS, Note_Examen, Crédits_UE, éventuellement Professeur, Filière
df_model = df.dropna(subset=["Note_Finale", "Note_DS", "Note_Examen"])
X = df_model[["Note_DS", "Note_Examen", "Crédits_UE"]].copy()

if use_prof_enc:
    # simple encoding : count of courses taught by prof -> proxy
    counts = df_model["Professeur"].value_counts().to_dict()
    X["Professeur_count"] = df_model["Professeur"].map(counts)

# one-hot filière
X = pd.concat([X, pd.get_dummies(df_model["Filière"], prefix="Filiere")], axis=1)
y = df_model["Note_Finale"].values

# train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=random_state)

st.subheader("Entraînement du modèle")
st.write(f"Jeu d'entraînement : {X_train.shape[0]} lignes — test : {X_test.shape[0]} lignes")

if model_choice == "RandomForest":
    model = RandomForestRegressor(n_estimators=150, random_state=random_state)
else:
    model = LinearRegression()

model.fit(X_train, y_train)
y_pred = model.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

st.metric("RMSE", f"{rmse:.3f}")
st.metric("MAE", f"{mae:.3f}")
st.metric("R²", f"{r2:.3f}")

# Feature importance (pour RF) ou coefficients (linéaire)
st.subheader("Importance des features / coefficients")
if model_choice == "RandomForest":
    importances = model.feature_importances_
    feat_imp = pd.DataFrame({"feature": X.columns, "importance": importances}).sort_values("importance", ascending=False).head(15)
    fig_imp = px.bar(feat_imp, x="feature", y="importance", title="Feature importance (RandomForest)")
    st.plotly_chart(fig_imp, use_container_width=True)
else:
    coeffs = model.coef_
    feat_imp = pd.DataFrame({"feature": X.columns, "coef": coeffs}).sort_values("coef", key=abs, ascending=False).head(15)
    fig_imp = px.bar(feat_imp, x="feature", y="coef", title="Coefficients (LinearRegression)")
    st.plotly_chart(fig_imp, use_container_width=True)

# Visualisation préd vs réel
st.subheader("Prédiction vs Réel (sample)")
vis_df = pd.DataFrame({"Réel": y_test, "Prédit": y_pred})
fig_scatter = px.scatter(vis_df, x="Réel", y="Prédit", marginal_x="histogram", marginal_y="histogram", title="Réel vs Prédit")
st.plotly_chart(fig_scatter, use_container_width=True)

# Prédiction interactive pour un cas donné
st.subheader("Prédire la note finale pour un cas individuel")
with st.form("predict_form"):
    ds_val = st.number_input("Note DS", 0.0, 20.0, 10.0, 0.1)
    exam_val = st.number_input("Note Examen", 0.0, 20.0, 11.0, 0.1)
    credits_val = st.selectbox("Crédits UE", sorted(df["Crédits_UE"].dropna().unique()))
    filiere_val = st.selectbox("Filière", df["Filière"].unique())
    prof_val = st.selectbox("Professeur (optionnel)", df["Professeur"].unique())
    submitted = st.form_submit_button("Prédire note finale")

    if submitted:
        X_new = {"Note_DS": ds_val, "Note_Examen": exam_val, "Crédits_UE": credits_val}
        if use_prof_enc:
            cnt = df["Professeur"].value_counts().get(prof_val, 1)
            X_new["Professeur_count"] = cnt
        # add filiére dummies
        for f in X.columns:
            if f.startswith("Filiere_"):
                X_new[f] = 1 if f == f"Filiere_{filiere_val}" else 0
        X_new = pd.DataFrame([X_new])[X.columns]  # ensure ordering
        pred = model.predict(X_new)[0]
        st.success(f"Note finale prédite : {pred:.2f} / 20")

st.info("Note : Ce modèle est un prototype. Pour production : features plus riches, gestion des déséquilibres, validation croisée approfondie et tests sur des cohorts séparées.")
