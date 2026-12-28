from pathlib import Path

import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Loan Approval Prediction",
    page_icon="🏦",
    layout="centered"
)

APP_DIR = Path(__file__).resolve().parent


@st.cache_resource
def load_model():
    model = joblib.load(APP_DIR / "Logistic_Regression.pkl")
    expected_columns = joblib.load(APP_DIR / "columns.pkl")
    return model, expected_columns


model, expected_columns = load_model()

st.title("🏦 Loan Approval Prediction")

st.markdown(
    "This app predicts whether a loan is likely to be approved "
    "based on the applicant's information."
)

st.info(
    "This model uses Logistic Regression and is intended "
    "for educational purposes only."
)

st.divider()
st.subheader("Applicant Information")

with st.form(key="loan_form"):

    gender = st.selectbox(
        "Gender",
        ["Male", "Female"]
    )

    married = st.selectbox(
        "Married",
        ["Yes", "No"]
    )

    dependents = st.selectbox(
        "Number of Dependents",
        ["0", "1", "2", "3+"]
    )

    education = st.selectbox(
        "Education",
        ["Graduate", "Not Graduate"]
    )

    self_employed = st.selectbox(
        "Self Employed",
        ["Yes", "No"]
    )

    applicant_income = st.number_input(
        "Applicant Income",
        min_value=0,
        value=5000,
        step=100
    )

    coapplicant_income = st.number_input(
        "Coapplicant Income",
        min_value=0.0,
        value=0.0,
        step=100.0
    )

    loan_amount = st.number_input(
        "Loan Amount (in thousands)",
        min_value=1.0,
        value=120.0,
        step=1.0
    )

    loan_amount_term = st.selectbox(
        "Loan Term (months)",
        [12, 36, 60, 84, 120, 180, 240, 300, 360, 480],
        index=8
    )

    credit_history = st.selectbox(
        "Credit History Meets Requirement",
        ["Yes", "No"]
    )

    property_area = st.selectbox(
        "Property Area",
        ["Urban", "Semiurban", "Rural"]
    )

    submit_button = st.form_submit_button(
        "Predict Loan Approval",
        use_container_width=True
    )


if submit_button:

    input_data = pd.DataFrame({
        "Gender": [1 if gender == "Male" else 0],

        "Married": [1 if married == "Yes" else 0],

        "Dependents": [
            3 if dependents == "3+" else int(dependents)
        ],

        "Education": [
            0 if education == "Graduate" else 1
        ],

        "Self_Employed": [
            1 if self_employed == "Yes" else 0
        ],

        "ApplicantIncome": [applicant_income],

        "CoapplicantIncome": [coapplicant_income],

        "LoanAmount": [loan_amount],

        "Loan_Amount_Term": [loan_amount_term],

        "Credit_History": [
            1 if credit_history == "Yes" else 0
        ],

        "Property_Area": [{
            "Rural": 0,
            "Semiurban": 1,
            "Urban": 2
        }[property_area]]
    })
    input_data = input_data[expected_columns]

    prediction = model.predict(input_data)[0]

    approval_index = list(model.classes_).index(1)
    probability = model.predict_proba(input_data)[0, approval_index]

    st.divider()
    st.subheader("Prediction Result")

    if prediction == 1:
        st.success("✅ Loan is likely to be approved.")
    else:
        st.error("❌ Loan is likely to be rejected.")

    st.metric(
        "Estimated Approval Probability",
        f"{probability:.1%}"
    )

    st.progress(float(probability))

st.divider()
st.caption("Created by Utsav Kumar Jha")
st.caption(
    "Educational ML project. Predictions should not be used "
    "for real-world lending decisions."
)