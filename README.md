# 📊 Apex Finance - Credit Risk Modelling & Assessment Engine

An interactive machine learning-powered web application built with Streamlit and Scikit-Learn to evaluate applicant creditworthiness, calculate credit scores, and predict loan default probabilities.

---

## 📸 Application Screenshots

### 🖼️ Application Dashboard Overview
![Apex Finance Dashboard Overview](assets/dashboard_overview.png)

### 🎯 Risk Assessment & Credit Score Results
![Apex Finance Assessment Results](assets/assessment_results.png)

---

## 🌟 Key Features

- **🎯 Machine Learning Risk Engine**: Predicts loan default probabilities and assigns credit scores ranging from **300 (Poor)** to **900 (Excellent)**.
- **🎨 Modern FinTech UI**: Sleek slate & emerald dark-mode interface built with custom styling and responsive typography.
- **📊 Real-Time Loan-to-Income (LTI) Ratio**: Dynamic indicator evaluating financial leverage in real time.
- **⚡ Interactive Quick Presets**: One-click profile testing (Low Risk, High Risk, Reset Defaults).
- **🏷️ Color-Coded Risk Ratings**: Visual tiers for `Excellent`, `Good`, `Average`, and `Poor` risk bands.

---

## 📁 Repository Structure

```
├── app/
│   ├── main.py                  # Main Streamlit UI application
│   ├── prediction_helper.py     # Prediction pipeline & risk scoring logic
│   └── artifacts/
│       └── model_data.joblib    # Trained model & scaler artifact
├── assets/
│   ├── dashboard_overview.png   # Dashboard UI screenshot
│   └── assessment_results.png   # Risk results UI screenshot
├── artifacts/
│   └── model_data.joblib        # Model artifact
├── dataset/                     # Training datasets (Bureau, Customers, Loans)
├── credit_risk_model_codebasics.ipynb  # Model training & EDA Notebook
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

---

## 🚀 Quick Start Guide

### 1. Clone the Repository
```bash
git clone https://github.com/fazal-shaikh/Apex-Finance-Credit-Risk-Modelling.git
cd Apex-Finance-Credit-Risk-Modelling
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Launch the Application
```bash
cd app
streamlit run main.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser to view the application.

---

## 🛠️ Built With

- **Python 3.10+**
- **Streamlit** - Web UI Framework
- **Scikit-Learn** - Logistic Regression Model & MinMaxScaler
- **Pandas & NumPy** - Data Processing
- **Joblib** - Model Serialization
