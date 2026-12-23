import streamlit as st
import pandas as pd
import joblib

# Load the trained model saved from your Jupyter Notebook
model = joblib.load("Risk_Model.pkl")

st.title("Healthcare Risk Stratification Model")

age = st.number_input("Enter Age", min_value=0)
length_of_stay = st.number_input("Enter Length of Stay (in days)", min_value=0)
treatment_cost = st.number_input("Enter Treatment Cost", min_value=0.0)
AbnormalLabCount = st.number_input("AbnormalLabCount", min_value=0)
if st.button("Predict"):
    input_data = pd.DataFrame({
        "Age": [age],
        "LengthOfStay": [length_of_stay],
        "TreatmentCost": [treatment_cost],
        "AbnormalLabCount": [AbnormalLabCount]
    }, columns=["Age", "LengthOfStay", "TreatmentCost", "AbnormalLabCount"])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.write(f"Risk Prediction: {'High Risk' if prediction == 1 else 'Low Risk'}")
    st.write(f"Risk Probability: {probability:.2%}") 