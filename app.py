import streamlit as st
import numpy as np
import joblib

# Load the saved model
model = joblib.load("liver_model.pkl")
scaler = joblib.load("scaler.pkl")



# Streamlit UI
st.title("Liver Disease Prediction App (ILPD) by Satyam")
st.write("Enter patient details below 👇")

# Input fields
age = st.number_input("Age", min_value=1, max_value=100)
gender = st.selectbox("Gender", ["Male", "Female"])
tot_bilirubin = st.number_input("Total Bilirubin")
direct_bilirubin = st.number_input("Direct Bilirubin")
alkphos = st.number_input("Alkaline Phosphotase")
sgpt = st.number_input("Alamine Aminotransferase")
sgot = st.number_input("Aspartate Aminotransferase")
tot_proteins = st.number_input("Total Proteins")
albumin = st.number_input("Albumin")
ag_ratio = st.number_input("Albumin-Globulin Ratio")

# Convert gender into numbers
gender = 1 if gender == "Male" else 0

# Prediction button
if st.button("Predict"):
    input_data = np.array([[age, tot_bilirubin, direct_bilirubin,
                            alkphos, sgpt, sgot,
                            tot_proteins, albumin, ag_ratio, gender]])
    
    result = model.predict(input_data)[0]

    if result == 1:
        st.error("⚠️ High Risk: The Patient Might Have Liver Disease")
    else:
        st.success("✅ Low Risk: The Patient is Not Likely to Have Liver Disease")
