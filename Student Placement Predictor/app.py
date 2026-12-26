from pathlib import Path

import streamlit as st
import pandas as pd
import joblib

APP_DIR = Path(__file__).resolve().parent

model = joblib.load(APP_DIR / "Naive_Bayes.pkl")
scaler = joblib.load(APP_DIR / "scaler.pkl")
expected_columns = joblib.load(APP_DIR / "columns.pkl")

st.title("Student Placement Predictor")
st.markdown("This app predicts whether a student will be placed or not based on their academic and personal attributes.")
st.markdown("Created By: Utsav Kumar Jha")

with st.form("placement_prediction_form"):
    st.subheader("Student details")
    left_column, right_column = st.columns(2)

    with left_column:
        cgpa = st.number_input("CGPA (out of 10)", min_value=0.0, max_value=10.0, value=7.5, step=0.1)
        internships = st.number_input("Internships", min_value=0, max_value=20, value=1, step=1)
        projects = st.number_input("Projects", min_value=0, max_value=20, value=2, step=1)
        workshops = st.number_input(
            "Workshops/Certifications", min_value=0, max_value=20, value=1, step=1
        )
        aptitude_score = st.number_input(
            "Aptitude test score (out of 100)", min_value=0, max_value=100, value=80, step=1
        )

    with right_column:
        soft_skills = st.number_input(
            "Soft skills rating (out of 5)", min_value=0.0, max_value=5.0, value=4.0, step=0.1
        )
        extracurricular_activities = st.selectbox(
            "Participates in extracurricular activities", options=["No", "Yes"]
        )
        placement_training = st.selectbox("Completed placement training", options=["No", "Yes"])
        ssc_marks = st.number_input("SSC marks (out of 100)", min_value=0, max_value=100, value=70, step=1)
        hsc_marks = st.number_input("HSC marks (out of 100)", min_value=0, max_value=100, value=75, step=1)

    submitted = st.form_submit_button("Predict placement")

if submitted:
    input_values = {
        "CGPA": cgpa,
        "Internships": internships,
        "Projects": projects,
        "Workshops/Certifications": workshops,
        "AptitudeTestScore": aptitude_score,
        "SoftSkillsRating": soft_skills,
        "ExtracurricularActivities": int(extracurricular_activities == "Yes"),
        "PlacementTraining": int(placement_training == "Yes"),
        "SSC_Marks": ssc_marks,
        "HSC_Marks": hsc_marks,
    }
    input_data = pd.DataFrame([input_values], columns=expected_columns)
    scaled_input = scaler.transform(input_data)
    prediction = int(model.predict(scaled_input)[0])
    class_labels = {0: "Not placed", 1: "Placed"}

    if prediction not in class_labels:
        raise ValueError(f"Unexpected placement prediction: {prediction}")

    st.subheader("Prediction")
    if prediction == 1:
        st.success(f"Likely to be {class_labels[prediction]}")
    else:
        st.warning(f"Likely to be {class_labels[prediction]}")

    probabilities = model.predict_proba(scaled_input)[0]
    class_index = list(model.classes_).index(prediction)
    st.metric("Prediction confidence", f"{probabilities[class_index]:.1%}")
