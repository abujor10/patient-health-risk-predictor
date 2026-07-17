# app.py
import streamlit as st
import numpy as np
import joblib

#  Set up the web app interface
st.title("🛡️ Patient Health Risk Predictor")
st.write("This application predicts if a patient is at risk using a pre-trained model.")

# Load the pre-trained model (Deserialization)
# No training code is needed here anymore!
model = joblib.load('model.pkl')

# Create UI sliders for inputs
st.header("Enter Patient Details:")
age = st.slider("Patient Age", min_value=1, max_value=100, value=30)
bp = st.slider("Blood Pressure (Systolic)", min_value=50, max_value=200, value=120)

# Predict using the loaded model when button is clicked
if st.button("Predict Threat"):
    input_data = np.array([[age, bp]])
    prediction = model.predict(input_data)
    
    if prediction[0] == 1:
        st.error("🚨 Warning: The patient is in the HIGH-RISK category!")
    else:
        st.success("✅ Safe: The patient appears to be in the LOW-RISK category.")