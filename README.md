<!-- ============== HEADER ============== -->
<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:1FA2FF,50:12D8FA,100:A6FFCB&height=200&section=header&text=Healthcare%20Analytics%20Dashboard&fontSize=40&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Interactive%20analytics%20%2B%20AI%20disease%20prediction&descAlignY=58&descSize=18" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/Chrishabh2002/HealthcareAnalyticsDashboard">
    <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=24&pause=1000&color=12D8FA&center=true&vCenter=true&width=600&lines=50%2C000+patient+records;Beautiful+interactive+dashboard;Random+Forest+disease+prediction;Built+with+Python+%2B+Streamlit+%2B+Plotly" alt="Typing SVG" />
  </a>
</p>

<!-- ============== BADGES ============== -->
<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Plotly-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
</p>

<p align="center">
  <img src="https://img.shields.io/github/repo-size/Chrishabh2002/HealthcareAnalyticsDashboard?style=flat-square&color=12D8FA" />
  <img src="https://img.shields.io/github/last-commit/Chrishabh2002/HealthcareAnalyticsDashboard?style=flat-square&color=1FA2FF" />
  <img src="https://img.shields.io/github/languages/top/Chrishabh2002/HealthcareAnalyticsDashboard?style=flat-square&color=A6FFCB" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" />
</p>

---

## 🌟 Overview

> **Healthcare Analytics Dashboard** is a local web application that transforms a **50,000-patient** synthetic healthcare dataset into a **beautiful, interactive dashboard** — and then uses a trained **Random Forest** machine-learning model to **predict a patient's disease** from their clinical and lifestyle inputs.

Everything runs on your own machine. No cloud, no database, no API keys — just Python, an Excel file, and a saved model. 🧠💙

<p align="center">
  <img src="https://user-images.githubusercontent.com/74038190/212284100-561aa473-3905-4a80-b561-0d28506553ee.gif" width="100%" />
</p>

---

## ✨ Features

The dashboard is organised into clean **tabs**, and every chart has a plain-English caption so you always know what you're looking at.

| | Feature | Description |
|---|---|---|
| 📊 | **Overview** | KPI cards (patients, avg age, BMI, stay), disease prevalence & treatment outcomes |
| 👥 | **Demographics** | Age histogram, gender split & department utilization |
| 🔬 | **Risk** | Risk-factor correlation heatmap + length-of-stay by disease |
| 📈 | **Trends** | Monthly hospital admission trend line |
| 🤖 | **Predict** | Enter patient details → predicted disease **with confidence %** and a **Low/Medium/High risk level** |
| 📋 | **Data** | Browse the filtered records and **download them as CSV** |
| 🎚️ | **Live Filters** | Filter the whole dashboard by disease & gender from the sidebar |
| ⚡ | **Cached & Fast** | Data and model are cached so the app stays snappy |

---

## 🧬 What Problem Does It Solve?

Hospitals and clinics collect huge amounts of patient data but often can't **see the story** inside it. This project answers questions like:

- *Which diseases are most common in our patient population?*
- *How are admissions trending month over month?*
- *Which risk factors move together?*
- *Given a new patient's vitals, what disease are they most likely to have?*

It turns raw rows into **decisions** — visually and predictively.

---

## 🏗️ How It Works (Architecture)

```mermaid
flowchart LR
    G["🧰 utils.py<br/>shared config + RiskScore"] -.-> B
    G -.-> D
    A[("📂 Excel Dataset<br/>50,000 patients")] --> B["🧪 train_model.py<br/>Train Random Forest"]
    B --> C["💾 models/*.pkl<br/>Model + Encoders"]
    A --> D["🖥️ app.py<br/>Streamlit Dashboard"]
    C --> D
    D --> E["📊 Interactive Charts (tabs)"]
    D --> F["🤖 Prediction + Confidence"]

    style G fill:#0466C8,stroke:#fff,color:#fff
    style A fill:#1FA2FF,stroke:#fff,color:#fff
    style B fill:#12D8FA,stroke:#fff,color:#000
    style C fill:#A6FFCB,stroke:#fff,color:#000
    style D fill:#FF4B4B,stroke:#fff,color:#fff
```

### The flow in plain English
1. **`utils.py`** is the single source of truth — it holds the file paths, the feature list, and the **RiskScore formula** so training and the app can never drift apart.
2. **`train_model.py`** reads the 50K-row Excel dataset, recomputes RiskScore from that shared formula, encodes text columns into numbers, trains a **300-tree Random Forest classifier** (stratified split), prints a per-class report, and saves the model + encoders to `models/`.
3. **`app.py`** loads the same dataset and the cached model, renders all the charts in **tabs**, and provides a prediction form. When you click **Predict**, it builds the feature row in the exact training order and shows the predicted disease **with a confidence % and a Low/Medium/High risk level**.
4. The **encoders** are the glue — they make sure user inputs are transformed *exactly* the same way as the training data.

---

## 📁 Project Structure

```
HealthcareAnalyticsDashboard/
├── 🖥️  app.py                  # The Streamlit dashboard + prediction UI
├── 🧪  train_model.py          # Trains & saves the ML model (run once)
├── 🧰  utils.py                 # Shared config + RiskScore formula (single source of truth)
├── 📦  requirements.txt        # Python dependencies
├── 📂  data/
│   └── Healthcare_50K_Correlated_Dataset.xlsx   # 50,000 patient records
├── 🤖  models/
│   ├── disease_model.pkl       # Trained Random Forest classifier
│   ├── encoders.pkl            # Label encoders for input features
│   └── disease_encoder.pkl     # Label encoder for the disease target
└── 🐍  venv/                    # Virtual environment (git-ignored)
```

---

## 📊 The Dataset

**50,000 rows × 18 columns** of synthetic, realistically-correlated patient data.

<details>
<summary><b>🔎 Click to see all columns</b></summary>

| Column | Type | Meaning |
|---|---|---|
| `PatientID` | text | Unique ID (P000001 …) |
| `Age` | int | Patient age |
| `Gender` | Male / Female | Gender |
| `BMI` | float | Body Mass Index |
| `Smoking` | Yes / No | Smoker? |
| `Alcohol` | Yes / No | Drinks alcohol? |
| `ExerciseLevel` | Low / Medium / High | Activity level |
| `BloodPressure` | int | Blood pressure |
| `Cholesterol` | int | Cholesterol |
| `BloodSugar` | int | Blood sugar |
| `FamilyHistory` | Yes / No | Family disease history |
| `Department` | text | Cardiology, Pulmonology, General Medicine, Preventive Care |
| `AdmissionDate` / `DischargeDate` | date | Stay window |
| `LengthOfStay` | int | Days admitted |
| `RiskScore` | float | Composite risk score |
| **`Disease`** | text | 🎯 **Prediction target** (5 classes) |
| `Outcome` | text | Recovered / Referred / Under Treatment |

</details>

**🎯 Disease distribution (target):**

| Disease | Patients |
|---|---:|
| 🩸 Diabetes | 14,251 |
| ❤️ Heart Disease | 12,847 |
| ✅ Healthy | 10,533 |
| 🫀 Hypertension | 6,554 |
| 🫁 Asthma | 5,815 |

---

## 🤖 The Machine Learning Model

<table>
<tr><td><b>Algorithm</b></td><td>Random Forest Classifier 🌲🌲🌲</td></tr>
<tr><td><b>Trees</b></td><td>300 estimators</td></tr>
<tr><td><b>Train / Test split</b></td><td>80% / 20% — <b>stratified</b> (random_state = 42)</td></tr>
<tr><td><b>Features (11)</b></td><td>Age, Gender, BMI, Smoking, Alcohol, ExerciseLevel, BloodPressure, Cholesterol, BloodSugar, FamilyHistory, RiskScore</td></tr>
<tr><td><b>Target</b></td><td>Disease (5 classes)</td></tr>
<tr><td><b>Evaluation</b></td><td>Accuracy + per-class precision / recall / F1 + confusion matrix</td></tr>
<tr><td><b>Library</b></td><td>scikit-learn</td></tr>
</table>

> ⚠️ **Note on accuracy:** the model scores ~**100%** on the held-out test set. That's expected here because the dataset is **synthetic and rule-generated**, so the model essentially learns those rules. On real-world hospital data you'd see a lower, more realistic score. `RiskScore` is recomputed from the shared formula in [utils.py](utils.py) so training and prediction stay perfectly consistent.

**Top feature importances:** `Age` › `BMI` › `BloodSugar` › `BloodPressure` › `RiskScore`

---

## 🚀 Getting Started

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Chrishabh2002/HealthcareAnalyticsDashboard.git
cd HealthcareAnalyticsDashboard
```

### 2️⃣ Create & activate a virtual environment
```bash
python -m venv venv
# Windows (PowerShell)
.\venv\Scripts\Activate.ps1
# macOS / Linux
source venv/bin/activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ (Optional) Re-train the model
> The trained model is already included, but you can rebuild it:
```bash
python train_model.py
```

### 5️⃣ Launch the dashboard 🎉
```bash
streamlit run app.py
```
Then open **http://localhost:8501** in your browser.

---

## 🧪 Try the Prediction (sample inputs)

Open the **🤖 Predict** tab and try these — each maps to that disease with ~98–100% confidence:

| Field | 🟢 Healthy | 🩸 Diabetes | ❤️ Heart Disease | 🫀 Hypertension | 🫁 Asthma |
|---|---|---|---|---|---|
| Age | 42 | 54 | 73 | 34 | 57 |
| BMI | 26 | **33** | 26 | 26 | 26 |
| Smoking | No | No | No | No | **Yes** |
| Blood Pressure | 125 | 145 | **153** | **170** | 136 |
| Cholesterol | 230 | 240 | 257 | 240 | 222 |
| Blood Sugar | 149 | **205** | 148 | 148 | 149 |
| Family History | No | Yes | Yes | No | No |

**Quick tells the model learned:** high BMI + blood sugar → *Diabetes*; old age + high BP → *Heart Disease*; very high BP → *Hypertension*; smoking → *Asthma*.

---

## 🛠️ Tech Stack

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,sklearn,git,github,vscode" />
</p>

| Library | Role |
|---|---|
| **Streamlit** | Web UI (dashboard + prediction form) |
| **Pandas** | Data loading & manipulation |
| **NumPy** | Numerical support |
| **Plotly** | Interactive charts |
| **scikit-learn** | Random Forest model + encoders |
| **openpyxl** | Reading the Excel dataset |
| **joblib** | Saving / loading the model |

---

## 🗺️ Roadmap

- [x] Add a per-class precision / recall / F1 report to evaluate the model
- [x] Cache the dataset & model load for speed
- [x] Make the prediction `RiskScore` consistent with training (shared `utils.py`)
- [x] Show prediction confidence + Low/Medium/High risk level
- [x] Organise the dashboard into tabs with plain-English captions
- [x] Add a data explorer with CSV download
- [ ] Deploy to Streamlit Community Cloud ☁️
- [ ] Add patient outcome (Recovered / Referred) prediction

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome!
Feel free to open an [issue](https://github.com/Chrishabh2002/HealthcareAnalyticsDashboard/issues) or submit a PR. ⭐ the repo if you like it!

---

## 📜 License

Distributed under the **MIT License**. Free to use, modify, and share.

---

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=0:A6FFCB,50:12D8FA,100:1FA2FF&height=120&section=footer" width="100%" />
</p>

<p align="center">
  Made with ❤️ and ☕ by <a href="https://github.com/Chrishabh2002"><b>Chrishabh2002</b></a>
</p>

<p align="center">
  <img src="https://komarev.com/ghpvc/?username=Chrishabh2002&style=flat-square&color=12D8FA&label=Repo+Views" />
</p>
