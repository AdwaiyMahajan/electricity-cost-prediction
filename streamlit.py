import streamlit as st
import requests

st.title("Electricity Cost Predictor")

col1, col2 = st.columns(2)

with col1:
    site_area = st.number_input("Site Area (sq ft)", min_value=0, value=3592)
    water_consumption = st.number_input("Water Consumption", min_value=0.0, value=145.7)
    recycling_rate = st.number_input("Recycling Rate (%)", min_value=0, max_value=100, value=62)
    resident_count = st.number_input("Resident Count", min_value=0, value=117)

with col2:
    structure_type = st.selectbox("Structure Type", ["Mixed-use", "Residential", "Commercial", "Industrial"])
    utilisation_rate = st.number_input("Utilisation Rate (%)", min_value=0, max_value=100, value=78)
    air_quality_index = st.number_input("Air Quality Index", min_value=0, value=45)
    issue_resolution_time = st.number_input("Issue Resolution Time (days)", min_value=0, value=3)

if st.button("Predict", type="primary"):
    response = requests.post("http://localhost:8000/predict", json={
        "site_area": site_area,
        "structure_type": structure_type,
        "water_consumption": water_consumption,
        "recycling_rate": recycling_rate,
        "utilisation_rate": utilisation_rate,
        "air_quality_index": air_quality_index,
        "issue_resolution_time": issue_resolution_time,
        "resident_count": resident_count,
    })
    result = response.json()
    st.metric(label="Predicted Electricity Cost", value=f"${result['predicted_cost']:.2f}")