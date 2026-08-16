import streamlit as st
import pandas as pd
from prediction_helper import predict

# ---------------------------------------------------------
# Page Configuration & Theme Setting
# ---------------------------------------------------------
st.set_page_config(
    page_title="Apex Finance | Credit Risk Engine",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------------
# Custom CSS Styling (FinTech Slate & Emerald Theme)
# ---------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Header Banner */
    .hero-banner {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        border: 1px solid #334155;
        border-radius: 16px;
        padding: 24px 32px;
        margin-bottom: 24px;
        box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.2);
    }
    
    .hero-title {
        color: #F8FAFC;
        font-size: 28px;
        font-weight: 800;
        margin: 0 0 6px 0;
        display: flex;
        align-items: center;
        gap: 12px;
    }
    
    .hero-subtitle {
        color: #94A3B8;
        font-size: 14px;
        margin: 0;
    }
    
    .badge-tag {
        background: rgba(16, 185, 129, 0.15);
        color: #10B981;
        border: 1px solid rgba(16, 185, 129, 0.3);
        font-size: 12px;
        padding: 4px 10px;
        border-radius: 20px;
        font-weight: 600;
    }

    /* Section Cards */
    .card-header {
        color: #38BDF8;
        font-size: 16px;
        font-weight: 700;
        margin-bottom: 16px;
        display: flex;
        align-items: center;
        gap: 8px;
        border-bottom: 1px solid #334155;
        padding-bottom: 8px;
    }
    
    /* Live Metric Display */
    .lti-box {
        background: #1E293B;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 16px;
        text-align: center;
        margin-top: 10px;
    }
    
    .lti-value {
        font-size: 24px;
        font-weight: 800;
        color: #F8FAFC;
    }
    
    .lti-label {
        font-size: 12px;
        color: #94A3B8;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    /* Result Cards */
    .result-card {
        background: #1E293B;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        border: 1px solid #334155;
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    .score-number {
        font-size: 42px;
        font-weight: 800;
        line-height: 1.1;
        margin: 8px 0;
    }

    /* Rating Badges */
    .rating-excellent {
        background: #064E3B;
        color: #34D399;
        border: 1px solid #059669;
        padding: 6px 16px;
        border-radius: 20px;
        font-weight: 700;
        display: inline-block;
    }
    .rating-good {
        background: #1E3A8A;
        color: #60A5FA;
        border: 1px solid #2563EB;
        padding: 6px 16px;
        border-radius: 20px;
        font-weight: 700;
        display: inline-block;
    }
    .rating-average {
        background: #78350F;
        color: #FBBF24;
        border: 1px solid #D97706;
        padding: 6px 16px;
        border-radius: 20px;
        font-weight: 700;
        display: inline-block;
    }
    .rating-poor {
        background: #881337;
        color: #FB7185;
        border: 1px solid #E11D48;
        padding: 6px 16px;
        border-radius: 20px;
        font-weight: 700;
        display: inline-block;
    }
    
    /* Calculate Button */
    div.stButton > button:first-child {
        background: linear-gradient(135deg, #059669 0%, #10B981 100%);
        color: white;
        font-weight: 700;
        font-size: 16px;
        border: none;
        border-radius: 12px;
        padding: 12px 28px;
        width: 100%;
        box-shadow: 0 4px 14px rgba(16, 185, 129, 0.4);
        transition: all 0.2s ease-in-out;
    }
    div.stButton > button:first-child:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.6);
        background: linear-gradient(135deg, #047857 0%, #059669 100%);
    }

    /* Preset Sidebar Buttons */
    .preset-btn {
        margin-bottom: 8px;
    }
</style>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Sidebar & Presets
# ---------------------------------------------------------
st.sidebar.markdown("## 🏦 Apex Finance")
st.sidebar.markdown("### Risk Engine Controls")

# Session state initialization for defaults
if 'age' not in st.session_state:
    st.session_state.age = 28
if 'income' not in st.session_state:
    st.session_state.income = 1200000
if 'loan_amount' not in st.session_state:
    st.session_state.loan_amount = 2560000
if 'loan_tenure_months' not in st.session_state:
    st.session_state.loan_tenure_months = 36
if 'avg_dpd_per_delinquency' not in st.session_state:
    st.session_state.avg_dpd_per_delinquency = 20
if 'delinquency_ratio' not in st.session_state:
    st.session_state.delinquency_ratio = 30
if 'credit_utilization_ratio' not in st.session_state:
    st.session_state.credit_utilization_ratio = 30
if 'num_open_accounts' not in st.session_state:
    st.session_state.num_open_accounts = 2
if 'residence_type' not in st.session_state:
    st.session_state.residence_type = 'Owned'
if 'loan_purpose' not in st.session_state:
    st.session_state.loan_purpose = 'Education'
if 'loan_type' not in st.session_state:
    st.session_state.loan_type = 'Unsecured'

st.sidebar.markdown("---")
st.sidebar.markdown("#### ⚡ Quick Presets")

def load_preset(preset_type):
    if preset_type == "low_risk":
        st.session_state.age = 35
        st.session_state.income = 2500000
        st.session_state.loan_amount = 1000000
        st.session_state.loan_tenure_months = 24
        st.session_state.avg_dpd_per_delinquency = 0
        st.session_state.delinquency_ratio = 0
        st.session_state.credit_utilization_ratio = 15
        st.session_state.num_open_accounts = 2
        st.session_state.residence_type = 'Owned'
        st.session_state.loan_purpose = 'Home'
        st.session_state.loan_type = 'Secured'
    elif preset_type == "high_risk":
        st.session_state.age = 22
        st.session_state.income = 400000
        st.session_state.loan_amount = 1500000
        st.session_state.loan_tenure_months = 60
        st.session_state.avg_dpd_per_delinquency = 45
        st.session_state.delinquency_ratio = 60
        st.session_state.credit_utilization_ratio = 85
        st.session_state.num_open_accounts = 4
        st.session_state.residence_type = 'Rented'
        st.session_state.loan_purpose = 'Personal'
        st.session_state.loan_type = 'Unsecured'
    elif preset_type == "reset":
        st.session_state.age = 28
        st.session_state.income = 1200000
        st.session_state.loan_amount = 2560000
        st.session_state.loan_tenure_months = 36
        st.session_state.avg_dpd_per_delinquency = 20
        st.session_state.delinquency_ratio = 30
        st.session_state.credit_utilization_ratio = 30
        st.session_state.num_open_accounts = 2
        st.session_state.residence_type = 'Owned'
        st.session_state.loan_purpose = 'Education'
        st.session_state.loan_type = 'Unsecured'

col_p1, col_p2 = st.sidebar.columns(2)
if col_p1.button("🟢 Low Risk", use_container_width=True):
    load_preset("low_risk")
    st.rerun()
if col_p2.button("🔴 High Risk", use_container_width=True):
    load_preset("high_risk")
    st.rerun()
if st.sidebar.button("🔄 Reset Defaults", use_container_width=True):
    load_preset("reset")
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.info("""
**Model Info:**
- Algorithm: Logistic Regression / Scikit-Learn
- Output Range: 300 (Poor) to 900 (Excellent)
- Features Evaluated: 11 Input Variables
""")

# ---------------------------------------------------------
# Hero Banner Header
# ---------------------------------------------------------
st.markdown("""
<div class="hero-banner">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <div>
            <h1 class="hero-title">📊 Apex Finance: Credit Risk Modelling</h1>
            <p class="hero-subtitle">Evaluate applicant default probability, calculate credit score, and generate instant risk rating</p>
        </div>
        <span class="badge-tag">v2.0 ML Model</span>
    </div>
</div>
""", unsafe_allow_html=True)

# ---------------------------------------------------------
# Input Form Section
# ---------------------------------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown('<div class="card-header">👤 Applicant Profile</div>', unsafe_allow_html=True)
    age = st.number_input('Age (Years)', min_value=18, max_value=100, step=1, value=st.session_state.age, key="input_age")
    residence_type = st.selectbox(
        'Residence Type', 
        ['Owned', 'Rented', 'Mortgage'], 
        index=['Owned', 'Rented', 'Mortgage'].index(st.session_state.residence_type),
        key="input_residence"
    )
    num_open_accounts = st.number_input(
        'Open Loan Accounts', 
        min_value=1, max_value=4, step=1, 
        value=st.session_state.num_open_accounts,
        key="input_accounts"
    )

with col2:
    st.markdown('<div class="card-header">💼 Financial Background</div>', unsafe_allow_html=True)
    income = st.number_input('Annual Income (₹)', min_value=0, value=st.session_state.income, step=50000, key="input_income")
    credit_utilization_ratio = st.slider(
        'Credit Utilization Ratio (%)', 
        min_value=0, max_value=100, 
        value=st.session_state.credit_utilization_ratio,
        key="input_utilization"
    )
    delinquency_ratio = st.slider(
        'Delinquency Ratio (%)', 
        min_value=0, max_value=100, 
        value=st.session_state.delinquency_ratio,
        key="input_delinquency"
    )
    avg_dpd_per_delinquency = st.number_input('Avg DPD (Days Past Due)', min_value=0, value=st.session_state.avg_dpd_per_delinquency, key="input_dpd")

with col3:
    st.markdown('<div class="card-header">📝 Loan Request</div>', unsafe_allow_html=True)
    loan_amount = st.number_input('Loan Amount (₹)', min_value=0, value=st.session_state.loan_amount, step=50000, key="input_amount")
    loan_tenure_months = st.number_input('Loan Tenure (Months)', min_value=1, step=1, value=st.session_state.loan_tenure_months, key="input_tenure")
    loan_purpose = st.selectbox(
        'Loan Purpose', 
        ['Education', 'Home', 'Auto', 'Personal'], 
        index=['Education', 'Home', 'Auto', 'Personal'].index(st.session_state.loan_purpose),
        key="input_purpose"
    )
    loan_type = st.selectbox(
        'Loan Type', 
        ['Unsecured', 'Secured'], 
        index=['Unsecured', 'Secured'].index(st.session_state.loan_type),
        key="input_type"
    )

# Real-time Loan to Income Calculation Card
loan_to_income_ratio = loan_amount / income if income > 0 else 0.0

if loan_to_income_ratio < 2.0:
    lti_color = "#10B981"
    lti_status = "Healthy Ratio (< 2.0x)"
elif loan_to_income_ratio <= 3.5:
    lti_color = "#F59E0B"
    lti_status = "Moderate Ratio (2.0x - 3.5x)"
else:
    lti_color = "#EF4444"
    lti_status = "High Leverage (> 3.5x)"

st.markdown(f"""
<div class="lti-box" style="border-left: 4px solid {lti_color};">
    <div style="display: flex; justify-content: space-between; align-items: center;">
        <span class="lti-label">Calculated Loan to Income (LTI) Ratio</span>
        <span style="color: {lti_color}; font-weight: 700; font-size: 13px;">{lti_status}</span>
    </div>
    <div class="lti-value">{loan_to_income_ratio:.2f}x</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ---------------------------------------------------------
# Predict Trigger & Results Display
# ---------------------------------------------------------
calc_col1, calc_col2, calc_col3 = st.columns([1, 2, 1])

with calc_col2:
    calculate_clicked = st.button('⚡ Calculate Risk & Credit Score', use_container_width=True)

if calculate_clicked:
    probability, credit_score, rating = predict(
        age, income, loan_amount, loan_tenure_months, avg_dpd_per_delinquency,
        delinquency_ratio, credit_utilization_ratio, num_open_accounts,
        residence_type, loan_purpose, loan_type
    )
    
    st.markdown("<hr style='border-color: #334155; margin: 24px 0;'>", unsafe_allow_html=True)
    st.subheader("🎯 Assessment Results")
    
    res_col1, res_col2, res_col3 = st.columns(3)
    
    # Credit Score Display
    with res_col1:
        score_color = "#34D399" if credit_score >= 750 else "#60A5FA" if credit_score >= 650 else "#FBBF24" if credit_score >= 500 else "#FB7185"
        st.markdown(f"""
        <div class="result-card">
            <div class="lti-label">Credit Score</div>
            <div class="score-number" style="color: {score_color};">{credit_score}</div>
            <div style="font-size: 12px; color: #94A3B8;">Range: 300 - 900</div>
        </div>
        """, unsafe_allow_html=True)

    # Risk Rating Display
    with res_col2:
        badge_class = (
            "rating-excellent" if rating == "Excellent" else
            "rating-good" if rating == "Good" else
            "rating-average" if rating == "Average" else
            "rating-poor"
        )
        st.markdown(f"""
        <div class="result-card">
            <div class="lti-label">Risk Rating Tier</div>
            <div style="margin: 16px 0;">
                <span class="{badge_class}">{rating}</span>
            </div>
            <div style="font-size: 12px; color: #94A3B8;">Category Band</div>
        </div>
        """, unsafe_allow_html=True)

    # Default Probability Display
    with res_col3:
        prob_pct = probability * 100
        prob_color = "#10B981" if prob_pct < 15 else "#F59E0B" if prob_pct < 35 else "#EF4444"
        st.markdown(f"""
        <div class="result-card">
            <div class="lti-label">Default Probability</div>
            <div class="score-number" style="color: {prob_color};">{prob_pct:.2f}%</div>
            <div style="font-size: 12px; color: #94A3B8;">Estimated Default Risk</div>
        </div>
        """, unsafe_allow_html=True)
        
    # Detailed Risk Summary Progress
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("##### 📈 Risk Profile Breakdown")
    st.progress(float(min(max(probability, 0.0), 1.0)))
    
    if rating in ['Excellent', 'Good']:
        st.success(f"✅ **Low Risk Application**: The credit score of **{credit_score}** ({rating}) indicates strong creditworthiness. Default probability is low at **{prob_pct:.2f}%**.")
    elif rating == 'Average':
        st.warning(f"⚠️ **Moderate Risk Application**: Credit score is **{credit_score}** ({rating}). Default probability stands at **{prob_pct:.2f}%**. Standard underwriting verification recommended.")
    else:
        st.error(f"🚨 **High Risk Application**: Credit score **{credit_score}** ({rating}) is below target threshold. Default probability is **{prob_pct:.2f}%**. Enhanced collateral or review required.")
