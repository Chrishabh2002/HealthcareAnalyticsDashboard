"""Train the disease-prediction model and save it to models/.

Run once:  python train_model.py
"""

import os

import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score, classification_report

from utils import (
    DATA_PATH,
    MODEL_DIR,
    MODEL_PATH,
    ENCODERS_PATH,
    DISEASE_ENCODER_PATH,
    CATEGORICAL_COLS,
    FEATURES,
    add_risk_score,
)

# Make sure the output folder exists.
os.makedirs(MODEL_DIR, exist_ok=True)

df = pd.read_excel(DATA_PATH)

# Recompute RiskScore from the shared formula so the model is trained on the
# exact same definition the app uses at prediction time.
df["RiskScore"] = add_risk_score(df)

# Encode categorical text columns into numbers, keeping each encoder so the
# app can apply the identical mapping later.
encoders = {}
for col in CATEGORICAL_COLS:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

target_encoder = LabelEncoder()
df["Disease"] = target_encoder.fit_transform(df["Disease"])

X = df[FEATURES]
y = df["Disease"]

# stratify=y keeps the class balance identical in train and test.
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y,
)

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42,
    n_jobs=-1,
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

acc = accuracy_score(y_test, pred)
print("Accuracy:", round(acc * 100, 2), "%\n")

# Per-class metrics matter here because the classes are imbalanced.
print("Classification report:")
print(
    classification_report(
        y_test,
        pred,
        target_names=target_encoder.classes_,
    )
)

print("Feature importances:")
for name, importance in sorted(
    zip(FEATURES, model.feature_importances_), key=lambda p: -p[1]
):
    print(f"  {name:15s} {importance:.4f}")

joblib.dump(model, MODEL_PATH)
joblib.dump(encoders, ENCODERS_PATH)
joblib.dump(target_encoder, DISEASE_ENCODER_PATH)

print("\nModel saved to", MODEL_DIR)
