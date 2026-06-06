import os

import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

from utils import (
    DATA_PATH,
    MODEL_PATH,
    ENCODERS_PATH,
    DISEASE_ENCODER_PATH,
    FEATURES,
    compute_risk_score,
    risk_category,
)

st.set_page_config(
    page_title="Healthcare Analytics Dashboard",
    page_icon="🏥",
    layout="wide",
)

st.title("🏥 Healthcare Analytics Dashboard")
st.caption(
    "Explore 50,000 patient records and predict a patient's likely disease. "
    "Use the filters on the left to focus the dashboard, then open any tab below."
)


# --------------------
# DATA & MODEL LOADING (cached so the app stays fast)
# --------------------

@st.cache_data
def load_data():
    df = pd.read_excel(DATA_PATH)
    df["AdmissionDate"] = pd.to_datetime(df["AdmissionDate"])
    return df


@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    encoders = joblib.load(ENCODERS_PATH)
    disease_encoder = joblib.load(DISEASE_ENCODER_PATH)
    return model, encoders, disease_encoder


full_df = load_data()

# --------------------
# SIDEBAR FILTERS
# --------------------

st.sidebar.header("🔎 Filters")
st.sidebar.caption("Pick values to narrow down the data. Leave empty to see everyone.")

selected_disease = st.sidebar.multiselect("Disease", full_df["Disease"].unique())
selected_gender = st.sidebar.multiselect("Gender", full_df["Gender"].unique())

df = full_df
if selected_disease:
    df = df[df["Disease"].isin(selected_disease)]
if selected_gender:
    df = df[df["Gender"].isin(selected_gender)]

st.sidebar.markdown("---")
st.sidebar.metric("Patients in view", f"{len(df):,}")

if df.empty:
    st.warning("No patients match the current filters. Try clearing some filters.")
    st.stop()

# --------------------
# TABS (keeps the page clean and organised)
# --------------------

tab_overview, tab_demo, tab_risk, tab_trend, tab_predict, tab_data = st.tabs(
    ["📊 Overview", "👥 Demographics", "🔬 Risk", "📈 Trends", "🤖 Predict", "📋 Data"]
)

# ===== OVERVIEW =====
with tab_overview:
    st.subheader("Key Numbers")
    st.caption("A quick health-check of the patients currently in view.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Patients", f"{len(df):,}")
    c2.metric("Average Age", round(df["Age"].mean(), 1))
    c3.metric("Average BMI", round(df["BMI"].mean(), 1))
    c4.metric("Avg Stay (days)", round(df["LengthOfStay"].mean(), 1))

    st.subheader("Disease Prevalence")
    st.caption("How many patients fall into each disease group.")
    disease_count = df["Disease"].value_counts().reset_index()
    disease_count.columns = ["Disease", "Count"]
    fig = px.bar(disease_count, x="Disease", y="Count", color="Disease")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Treatment Outcomes")
    st.caption("What happened to patients after care (Recovered / Referred / Under Treatment).")
    outcome = df["Outcome"].value_counts().reset_index()
    outcome.columns = ["Outcome", "Count"]
    fig = px.pie(outcome, names="Outcome", values="Count", hole=0.4)
    st.plotly_chart(fig, use_container_width=True)

# ===== DEMOGRAPHICS =====
with tab_demo:
    st.subheader("Age Distribution")
    st.caption("The spread of patient ages. Taller bars = more patients in that age range.")
    fig = px.histogram(df, x="Age", nbins=30)
    st.plotly_chart(fig, use_container_width=True)

    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Gender Split")
        fig = px.pie(df, names="Gender", hole=0.4)
        st.plotly_chart(fig, use_container_width=True)
    with col_b:
        st.subheader("Department Utilization")
        st.caption("Which departments see the most patients.")
        dept = df["Department"].value_counts().reset_index()
        dept.columns = ["Department", "Count"]
        fig = px.bar(dept, x="Department", y="Count", color="Department")
        st.plotly_chart(fig, use_container_width=True)

# ===== RISK =====
with tab_risk:
    st.subheader("Risk Factor Correlation")
    st.caption(
        "How risk factors move together. Values near 1 (blue) move in the same "
        "direction; near -1 (red) move in opposite directions; near 0 means no link."
    )
    corr_cols = ["Age", "BMI", "BloodPressure", "Cholesterol", "BloodSugar", "RiskScore"]
    corr = df[corr_cols].corr()
    fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", aspect="auto")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Length of Stay by Disease")
    st.caption("How long patients stay in hospital, grouped by disease.")
    fig = px.box(df, x="Disease", y="LengthOfStay", color="Disease")
    st.plotly_chart(fig, use_container_width=True)

# ===== TRENDS =====
with tab_trend:
    st.subheader("Hospital Admissions Over Time")
    st.caption("Number of patients admitted each month.")
    monthly = (
        df.groupby(df["AdmissionDate"].dt.to_period("M"))
        .size()
        .reset_index(name="Admissions")
    )
    monthly["AdmissionDate"] = monthly["AdmissionDate"].astype(str)
    fig = px.line(monthly, x="AdmissionDate", y="Admissions", markers=True)
    st.plotly_chart(fig, use_container_width=True)

# ===== PREDICT =====
with tab_predict:
    st.subheader("Disease Prediction")
    st.caption(
        "Enter a patient's details and the model will predict their most likely "
        "disease. This is a demo on synthetic data — not real medical advice."
    )

    if not all(os.path.exists(p) for p in (MODEL_PATH, ENCODERS_PATH, DISEASE_ENCODER_PATH)):
        st.error("Model files not found. Run `python train_model.py` first.")
    else:
        model, encoders, disease_encoder = load_artifacts()

        col1, col2, col3 = st.columns(3)
        with col1:
            age = st.number_input("Age", 18, 100, 30)
            gender = st.selectbox("Gender", ["Male", "Female"])
        with col2:
            bmi = st.number_input("BMI", 10.0, 50.0, 25.0)
            smoking = st.selectbox("Smoking", ["Yes", "No"])
        with col3:
            alcohol = st.selectbox("Alcohol", ["Yes", "No"])
            exercise = st.selectbox("Exercise", ["Low", "Medium", "High"])

        bp = st.number_input("Blood Pressure", 80, 250, 120)
        chol = st.number_input("Cholesterol", 100, 400, 180)
        sugar = st.number_input("Blood Sugar", 50, 400, 120)
        family = st.selectbox("Family History", ["Yes", "No"])

        # Same RiskScore formula the model was trained on (see utils.py).
        risk = compute_risk_score(age, bmi, smoking, alcohol, family, bp, chol, sugar)
        label, emoji = risk_category(risk)
        st.info(f"Risk level for these inputs: {emoji} **{label}**  (RiskScore {risk:.1f})")

        if st.button("Predict Disease", type="primary"):
            values = {
                "Age": age,
                "Gender": encoders["Gender"].transform([gender])[0],
                "BMI": bmi,
                "Smoking": encoders["Smoking"].transform([smoking])[0],
                "Alcohol": encoders["Alcohol"].transform([alcohol])[0],
                "ExerciseLevel": encoders["ExerciseLevel"].transform([exercise])[0],
                "BloodPressure": bp,
                "Cholesterol": chol,
                "BloodSugar": sugar,
                "FamilyHistory": encoders["FamilyHistory"].transform([family])[0],
                "RiskScore": risk,
            }
            row = pd.DataFrame([[values[f] for f in FEATURES]], columns=FEATURES)

            prediction = model.predict(row)
            disease = disease_encoder.inverse_transform(prediction)[0]
            proba = model.predict_proba(row)[0]
            confidence = proba.max() * 100

            st.success(f"Predicted Disease: **{disease}**  ·  Confidence: {confidence:.1f}%")

            proba_df = pd.DataFrame(
                {"Disease": disease_encoder.classes_, "Probability": proba}
            ).sort_values("Probability", ascending=False)
            st.caption("How likely each disease is for this patient:")
            st.bar_chart(proba_df.set_index("Disease"))

# ===== DATA =====
with tab_data:
    st.subheader("Patient Records")
    st.caption("The raw data behind the dashboard (after filters). Download it as CSV below.")
    st.dataframe(df, use_container_width=True, height=420)
    st.download_button(
        "⬇️ Download as CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="patients_filtered.csv",
        mime="text/csv",
    )
