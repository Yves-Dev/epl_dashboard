from sklearn.linear_model import LinearRegression
import pandas as pd
import numpy as np

def train_model(df):
    df = df.copy()
    X = df[["Note_DS", "Note_Examen"]]
    y = df["Note_Finale"]
    
    model = LinearRegression()
    model.fit(X, y)
    return model

def predict_for_student(df, model, student_name):
    dff = df[df["Nom_Etudiant"] == student_name].mean()
    X = np.array([[dff["Note_DS"], dff["Note_Examen"]]])
    return model.predict(X)[0]
