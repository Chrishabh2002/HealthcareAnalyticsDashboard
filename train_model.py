import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

df = pd.read_excel("data/Healthcare_50K_Correlated_Dataset.xlsx")

categorical_cols = [
    "Gender",
    "Smoking",
    "Alcohol",
    "ExerciseLevel",
    "FamilyHistory"
]

encoders = {}

for col in categorical_cols:
    le = LabelEncoder()
    df[col] = le.fit_transform(df[col])
    encoders[col] = le

target_encoder = LabelEncoder()
df["Disease"] = target_encoder.fit_transform(df["Disease"])

X = df[
    [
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
]

y = df["Disease"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=300,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

acc = accuracy_score(y_test, pred)

print("Accuracy:", round(acc * 100, 2), "%")

joblib.dump(model, "models/disease_model.pkl")
joblib.dump(encoders, "models/encoders.pkl")
joblib.dump(target_encoder, "models/disease_encoder.pkl")

print("Model Saved")