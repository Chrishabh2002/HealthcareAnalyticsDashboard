"""Shared configuration and helpers used by both training and the dashboard.

Keeping these in one place guarantees that the model is trained on exactly the
same feature definitions that the app feeds in at prediction time. In
particular, RiskScore is derived from a single formula here so training and
prediction can never drift apart.
"""

import numpy as np

DATA_PATH = "data/Healthcare_50K_Correlated_Dataset.xlsx"
MODEL_DIR = "models"

MODEL_PATH = f"{MODEL_DIR}/disease_model.pkl"
ENCODERS_PATH = f"{MODEL_DIR}/encoders.pkl"
DISEASE_ENCODER_PATH = f"{MODEL_DIR}/disease_encoder.pkl"

# Text columns that get label-encoded into numbers.
CATEGORICAL_COLS = ["Gender", "Smoking", "Alcohol", "ExerciseLevel", "FamilyHistory"]

# The 11 features the model is trained on, in this exact order.
FEATURES = [
    "Age",
    "Gender",
    "BMI",
    "Smoking",
    "Alcohol",
    "ExerciseLevel",
    "BloodPressure",
    "Cholesterol",
    "BloodSugar",
    "FamilyHistory",
    "RiskScore",
]

# Single source of truth for the RiskScore weights.
RISK_WEIGHTS = {
    "age": 0.35,
    "bmi": 1.1,
    "smoking": 15,
    "alcohol": 8,
    "family": 15,
    "bp_coef": 0.25,
    "bp_base": 100,
    "chol_coef": 0.08,
    "chol_base": 140,
    "sugar_coef": 0.12,
    "sugar_base": 70,
}


def compute_risk_score(age, bmi, smoking, alcohol, family, bp, chol, sugar):
    """Compute RiskScore for a single patient.

    smoking / alcohol / family are the raw "Yes"/"No" strings.
    """
    w = RISK_WEIGHTS
    return (
        age * w["age"]
        + bmi * w["bmi"]
        + (w["smoking"] if smoking == "Yes" else 0)
        + (w["alcohol"] if alcohol == "Yes" else 0)
        + (w["family"] if family == "Yes" else 0)
        + (bp - w["bp_base"]) * w["bp_coef"]
        + (chol - w["chol_base"]) * w["chol_coef"]
        + (sugar - w["sugar_base"]) * w["sugar_coef"]
    )


def risk_category(score):
    """Turn a numeric RiskScore into a simple Low / Medium / High label.

    Thresholds are based on the dataset's RiskScore distribution
    (roughly: low quartile ~80, high quartile ~110).
    """
    if score < 80:
        return "Low", "🟢"
    if score < 110:
        return "Medium", "🟠"
    return "High", "🔴"


def add_risk_score(df):
    """Vectorised RiskScore for a whole DataFrame (raw, un-encoded columns).

    Returns a new RiskScore Series using the same weights as
    ``compute_risk_score`` so training and prediction stay consistent.
    """
    w = RISK_WEIGHTS
    return (
        df["Age"] * w["age"]
        + df["BMI"] * w["bmi"]
        + np.where(df["Smoking"] == "Yes", w["smoking"], 0)
        + np.where(df["Alcohol"] == "Yes", w["alcohol"], 0)
        + np.where(df["FamilyHistory"] == "Yes", w["family"], 0)
        + (df["BloodPressure"] - w["bp_base"]) * w["bp_coef"]
        + (df["Cholesterol"] - w["chol_base"]) * w["chol_coef"]
        + (df["BloodSugar"] - w["sugar_base"]) * w["sugar_coef"]
    )
