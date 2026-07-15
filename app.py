import streamlit as st
import pickle
import numpy as np
from datetime import datetime

from utils import generate_pdf

# Load CSS
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()


st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)
st.sidebar.title("❤️ Cardio Care AI")

st.sidebar.markdown("---")

st.sidebar.info(
    """
    **Heart Disease Prediction System**

    
    """
)

st.sidebar.markdown("---")

st.sidebar.success("A Healthy Heart is a Happy heart! ❤️")

st.title("🏥 Cardio Care AI")

st.markdown(
"""
### Machine Learning Based Heart Disease Prediction System
"""
)

st.markdown("---")

model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.title("❤️ Cardiovascular Disease Prediction System")
st.write("Enter the patient details below to predict the possibility of heart disease.")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:

    age = st.number_input("Age (Years)", 1, 120, 45)

    gender = st.selectbox(
        "Gender",
        ["Female", "Male"]
    )

    height = st.number_input("Height (cm)", 100, 250, 170)

    weight = st.number_input("Weight (kg)", 20, 250, 70)

    ap_hi = st.number_input(
        "Systolic Blood Pressure",
        50,
        250,
        120
    )

    ap_lo = st.number_input(
        "Diastolic Blood Pressure",
        30,
        200,
        80
    )

# -------------------------------
# Right Column
# -------------------------------
with col2:

    cholesterol = st.selectbox(
        "Cholesterol Level",
        [
            "Normal",
            "Above Normal",
            "Well Above Normal"
        ]
    )

    gluc = st.selectbox(
        "Glucose Level",
        [
            "Normal",
            "Above Normal",
            "Well Above Normal"
        ]
    )

    smoke = st.selectbox(
        "Smoking",
        [
            "No",
            "Yes"
        ]
    )

    alco = st.selectbox(
        "Alcohol Consumption",
        [
            "No",
            "Yes"
        ]
    )

    active = st.selectbox(
        "Physical Activity",
        [
            "No",
            "Yes"
        ]
    )


gender = 1 if gender == "Female" else 2

cholesterol = {
    "Normal": 1,
    "Above Normal": 2,
    "Well Above Normal": 3
}[cholesterol]

gluc = {
    "Normal": 1,
    "Above Normal": 2,
    "Well Above Normal": 3
}[gluc]

smoke = 1 if smoke == "Yes" else 0
alco = 1 if alco == "Yes" else 0
active = 1 if active == "Yes" else 0


if st.button("Predict"):

    patient = np.array([[
        age,
        gender,
        height,
        weight,
        ap_hi,
        ap_lo,
        cholesterol,
        gluc,
        smoke,
        alco,
        active
    ]])

    patient = scaler.transform(patient)

    prediction = model.predict(patient)
    
    probability = model.predict_proba(patient)

    confidence = probability[0][1] * 100

    st.metric(
        "Risk Probability",
        f"{confidence:.2f}%"
    )

    st.progress(int(confidence))

    st.markdown("---")

    if prediction[0] == 1:

        st.error("⚠️ Heart Disease Detected")

        st.subheader("Health Recommendations")

        st.write("• Visit a cardiologist.")

        st.write("• Reduce salt intake.")

        st.write("• Exercise regularly.")

        st.write("• Maintain healthy body weight.")

        st.write("• Monitor blood pressure.")

    else:

        st.success("✅ No Heart Disease Detected")

        st.subheader("Health Tips")

        st.write("• Continue exercising.")

        st.write("• Maintain a balanced diet.")

        st.write("• Get regular health check-ups.")
        
with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)      