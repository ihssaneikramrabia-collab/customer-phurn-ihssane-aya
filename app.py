
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Churn Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# CUSTOM CSS
# =========================
st.markdown("""
<style>
.stApp {
    background: #0B1020;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background: #11182B;
    border-right: 1px solid #27334D;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #F8FAFC;
}

.subtitle {
    color: #94A3B8;
    font-size: 15px;
}

.metric-card {
    background: linear-gradient(135deg, #18233D, #202B48);
    padding: 23px;
    border-radius: 15px;
    border: 1px solid #33415F;
    min-height: 125px;
}

.metric-label {
    color: #A5B4CC;
    font-size: 14px;
}

.metric-value {
    color: #FFFFFF;
    font-size: 30px;
    font-weight: 800;
    margin-top: 8px;
}

.section-card {
    background: #151F35;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #2B3955;
    margin-bottom: 15px;
}

div.stButton > button {
    background: linear-gradient(90deg, #7C3AED, #06B6D4);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 25px;
    font-weight: bold;
    width: 100%;
}

div.stButton > button:hover {
    color: white;
    border: 1px solid #A78BFA;
}

h1, h2, h3 {
    color: #F8FAFC !important;
}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {
    background-color: #202B43;
    border-color: #34435F;
}

label {
    color: #CBD5E1 !important;
}

</style>
""", unsafe_allow_html=True)

# =========================
# LOAD MODEL
# =========================
@st.cache_resource
def load_model():
    return joblib.load("C:\\Users\\GRAM\\Desktop\\TP3 ML\\best_churn_model.pkl")

try:
    model = load_model()
    model_loaded = True
except Exception as e:
    model_loaded = False
    st.error(f"Model loading error: {e}")

# =========================
# SIDEBAR
# =========================
with st.sidebar:
    st.markdown("# 📊 ChurnAI")
    st.caption("Customer Analytics Platform")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        ["🏠 Dashboard", "🔮 Predict Churn", "ℹ️ About"],
        label_visibility="visible"
    )

    st.divider()
    st.markdown("### 🤖 Model Information")
    st.success("XGBoost")
    st.caption("Customer Churn Prediction")
    st.caption("Version 1.0")

# =========================
# DASHBOARD
# =========================
if page == "🏠 Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to ChurnAI 👋</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">Customer retention and churn analytics dashboard</div>',
        unsafe_allow_html=True
    )

    st.write("")
    st.markdown("### 📈 Business Overview")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="metric-card">
        <div class="metric-label">👥 Total Customers</div>
        <div class="metric-value">7,043</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="metric-card">
        <div class="metric-label">⚠️ Churn Rate</div>
        <div class="metric-value">26.54%</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="metric-card">
        <div class="metric-label">✅ Retained Customers</div>
        <div class="metric-value">73.46%</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    left, right = st.columns(2)

    with left:
        st.markdown("### 📊 Churn Distribution")

        churn_data = pd.DataFrame({
            "Status": ["No Churn", "Churn"],
            "Customers": [5174, 1869]
        })

        st.bar_chart(
            churn_data.set_index("Status"),
            color="#8B5CF6"
        )

    with right:
        st.markdown("### 🎯 Customer Retention")

        retention_data = pd.DataFrame({
            "Category": ["Retained", "Churned"],
            "Percentage": [73.46, 26.54]
        })

        st.bar_chart(
            retention_data.set_index("Category"),
            color="#06B6D4"
        )

    st.markdown("""
    <div class="section-card">
    <h3>💡 Business Insight</h3>
    <p>Approximately 26.54% of customers have left the company.
    Identifying customers at risk of leaving can help the company
    develop better retention strategies.</p>
    </div>
    """, unsafe_allow_html=True)

# =========================
# PREDICTION PAGE
# =========================
elif page == "🔮 Predict Churn":

    st.markdown(
        '<div class="main-title">Customer Churn Prediction 🔮</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="subtitle">Enter customer details to predict churn risk.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    with st.form("prediction_form"):

        st.markdown("### 👤 Personal Information")

        c1, c2, c3 = st.columns(3)

        with c1:
            gender = st.selectbox("Gender", ["Female", "Male"])
            senior = st.selectbox("Senior Citizen", [0, 1])

        with c2:
            partner = st.selectbox("Partner", ["Yes", "No"])
            dependents = st.selectbox("Dependents", ["Yes", "No"])

        with c3:
            tenure = st.slider("Tenure (months)", 0, 72, 12)

        st.divider()
        st.markdown("### 📞 Phone & Internet Services")

        c1, c2, c3 = st.columns(3)

        with c1:
            phone = st.selectbox("Phone Service", ["Yes", "No"])
            lines = st.selectbox(
                "Multiple Lines",
                ["Yes", "No", "No phone service"]
            )
            internet = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

        with c2:
            security = st.selectbox(
                "Online Security",
                ["Yes", "No", "No internet service"]
            )
            backup = st.selectbox(
                "Online Backup",
                ["Yes", "No", "No internet service"]
            )
            protection = st.selectbox(
                "Device Protection",
                ["Yes", "No", "No internet service"]
            )

        with c3:
            support = st.selectbox(
                "Tech Support",
                ["Yes", "No", "No internet service"]
            )
            tv = st.selectbox(
                "Streaming TV",
                ["Yes", "No", "No internet service"]
            )
            movies = st.selectbox(
                "Streaming Movies",
                ["Yes", "No", "No internet service"]
            )

        st.divider()
        st.markdown("### 💳 Contract & Billing")

        c1, c2 = st.columns(2)

        with c1:
            contract = st.selectbox(
                "Contract",
                ["Month-to-month", "One year", "Two year"]
            )

            paperless = st.selectbox(
                "Paperless Billing",
                ["Yes", "No"]
            )

            payment = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)"
                ]
            )

        with c2:
            monthly = st.number_input(
                "Monthly Charges ($)",
                min_value=0.0,
                value=70.0,
                step=1.0
            )

            total = st.number_input(
                "Total Charges ($)",
                min_value=0.0,
                value=840.0,
                step=10.0
            )

        st.write("")
        submitted = st.form_submit_button(
            "🚀 Predict Customer Churn"
        )

    if submitted:

        if not model_loaded:
            st.error("The model could not be loaded.")
        else:

            input_data = pd.DataFrame([{
                "gender": gender,
                "SeniorCitizen": senior,
                "Partner": partner,
                "Dependents": dependents,
                "tenure": tenure,
                "PhoneService": phone,
                "MultipleLines": lines,
                "InternetService": internet,
                "OnlineSecurity": security,
                "OnlineBackup": backup,
                "DeviceProtection": protection,
                "TechSupport": support,
                "StreamingTV": tv,
                "StreamingMovies": movies,
                "Contract": contract,
                "PaperlessBilling": paperless,
                "PaymentMethod": payment,
                "MonthlyCharges": monthly,
                "TotalCharges": total
            }])

            try:
                prediction = model.predict(input_data)[0]

                probability = None

                if hasattr(model, "predict_proba"):
                    probabilities = model.predict_proba(input_data)[0]
                    classes = list(model.classes_)

                    if 1 in classes:
                        probability = probabilities[classes.index(1)]

                st.divider()
                st.markdown("### 🎯 Prediction Results")

                if prediction == 1:
                    st.error("⚠️ Customer is likely to churn!")
                else:
                    st.success("✅ Customer is likely to stay!")

                if probability is not None:

                    churn_percentage = probability * 100

                    st.markdown("### Churn Probability")

                    st.progress(float(probability))

                    st.markdown(
                        f"### {churn_percentage:.2f}%"
                    )

                    if churn_percentage < 30:
                        st.success("🟢 Low Churn Risk")

                    elif churn_percentage < 60:
                        st.warning("🟡 Medium Churn Risk")

                    else:
                        st.error("🔴 High Churn Risk")

                st.caption(
                    "Prediction generated using the trained XGBoost model."
                )

            except Exception as e:
                st.error(f"Prediction error: {e}")

# =========================
# ABOUT PAGE
# =========================
elif page == "ℹ️ About":

    st.markdown(
        '<div class="main-title">About ChurnAI</div>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="section-card">
    <h3>📊 Project Overview</h3>
    <p>Customer Churn Prediction is a Machine Learning project
    designed to predict whether a customer is likely to leave
    a telecommunications company.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🤖 Machine Learning Model")

    st.info("XGBoost Classifier")

    st.markdown("### 📌 Dataset Information")

    st.write("- Total records: 7,043")
    st.write("- Features: 19")
    st.write("- Target: Churn")
    st.write("- Classes: Yes / No")

    st.markdown("### 🎯 Project Objective")

    st.write(
        "Help businesses identify customers at risk of leaving "
        "and improve customer retention."
    )

    st.caption("Developed as a Machine Learning academic project.")
