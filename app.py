import streamlit as st
import pandas as pd
import plotly.express as px
import joblib

st.set_page_config(
    page_title="Healthcare Analytics Dashboard",
    layout="wide"
)

st.title("🏥 Healthcare Analytics Dashboard")

df = pd.read_excel(
    "data/Healthcare_50K_Correlated_Dataset.xlsx"
)

# --------------------
# SIDEBAR
# --------------------

st.sidebar.header("Filters")

selected_disease = st.sidebar.multiselect(
    "Disease",
    df["Disease"].unique()
)

selected_gender = st.sidebar.multiselect(
    "Gender",
    df["Gender"].unique()
)

if selected_disease:
    df = df[df["Disease"].isin(selected_disease)]

if selected_gender:
    df = df[df["Gender"].isin(selected_gender)]

# --------------------
# KPI CARDS
# --------------------

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "Total Patients",
        len(df)
    )

with c2:
    st.metric(
        "Average Age",
        round(df["Age"].mean(), 1)
    )

with c3:
    st.metric(
        "Average BMI",
        round(df["BMI"].mean(), 1)
    )

with c4:
    st.metric(
        "Avg Stay",
        round(df["LengthOfStay"].mean(), 1)
    )

# --------------------
# DISEASE PREVALENCE
# --------------------

st.subheader("Disease Prevalence")

disease_count = (
    df["Disease"]
    .value_counts()
    .reset_index()
)

disease_count.columns = [
    "Disease",
    "Count"
]

fig = px.bar(
    disease_count,
    x="Disease",
    y="Count"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------
# AGE ANALYSIS
# --------------------

st.subheader("Age Distribution")

fig = px.histogram(
    df,
    x="Age",
    nbins=30
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------
# GENDER ANALYSIS
# --------------------

st.subheader("Gender Distribution")

fig = px.pie(
    df,
    names="Gender"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------
# DEPARTMENT ANALYSIS
# --------------------

st.subheader("Department Utilization")

dept = (
    df["Department"]
    .value_counts()
    .reset_index()
)

dept.columns = [
    "Department",
    "Count"
]

fig = px.bar(
    dept,
    x="Department",
    y="Count"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------
# CORRELATION
# --------------------

st.subheader("Risk Factor Correlation")

corr_cols = [
    "Age",
    "BMI",
    "BloodPressure",
    "Cholesterol",
    "BloodSugar",
    "RiskScore"
]

corr = df[corr_cols].corr()

fig = px.imshow(
    corr,
    text_auto=True
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------
# HOSPITAL UTILIZATION
# --------------------

st.subheader("Hospital Utilization Trend")

df["AdmissionDate"] = pd.to_datetime(
    df["AdmissionDate"]
)

monthly = (
    df
    .groupby(
        df["AdmissionDate"].dt.to_period("M")
    )
    .size()
    .reset_index(name="Admissions")
)

monthly["AdmissionDate"] = (
    monthly["AdmissionDate"]
    .astype(str)
)

fig = px.line(
    monthly,
    x="AdmissionDate",
    y="Admissions"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# --------------------
# PREDICTION
# --------------------

st.header("Disease Prediction")

model = joblib.load(
    "models/disease_model.pkl"
)

encoders = joblib.load(
    "models/encoders.pkl"
)

disease_encoder = joblib.load(
    "models/disease_encoder.pkl"
)

col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input(
        "Age",
        18,
        100,
        30
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

with col2:
    bmi = st.number_input(
        "BMI",
        10.0,
        50.0,
        25.0
    )

    smoking = st.selectbox(
        "Smoking",
        ["Yes", "No"]
    )

with col3:
    alcohol = st.selectbox(
        "Alcohol",
        ["Yes", "No"]
    )

    exercise = st.selectbox(
        "Exercise",
        ["Low", "Medium", "High"]
    )

bp = st.number_input(
    "Blood Pressure",
    80,
    250,
    120
)

chol = st.number_input(
    "Cholesterol",
    100,
    400,
    180
)

sugar = st.number_input(
    "Blood Sugar",
    50,
    400,
    120
)

family = st.selectbox(
    "Family History",
    ["Yes", "No"]
)

risk = (
    age * 0.35
    + bmi * 1.1
    + (15 if smoking == "Yes" else 0)
    + (8 if alcohol == "Yes" else 0)
    + (15 if family == "Yes" else 0)
    + (bp - 100) * 0.25
    + (chol - 140) * 0.08
    + (sugar - 70) * 0.12
)

gender = encoders["Gender"].transform([gender])[0]
smoking = encoders["Smoking"].transform([smoking])[0]
alcohol = encoders["Alcohol"].transform([alcohol])[0]
exercise = encoders["ExerciseLevel"].transform([exercise])[0]
family = encoders["FamilyHistory"].transform([family])[0]

if st.button("Predict Disease"):

    prediction = model.predict([[
        age,
        gender,
        bmi,
        smoking,
        alcohol,
        exercise,
        bp,
        chol,
        sugar,
        family,
        risk
    ]])

    disease = disease_encoder.inverse_transform(
        prediction
    )[0]

    st.success(
        f"Predicted Disease: {disease}"
    )