import streamlit as st
from capture import capture_image
from measurements import calculate_measurements
from sizing import suggest_size
import pandas as pd

st.title("Virtual Tailoring System")

name = st.text_input("Customer Name")
height = st.number_input("Height (cm)", min_value=50, max_value=250)

if st.button("Capture Image & Suggest Size"):
    image_file = capture_image()
    measurements = calculate_measurements(image_file, height)
    size = suggest_size(measurements["chest_cm"])
    
    st.write(f"Suggested size for {name}: {size}")
    
    # Save profile
    profile_data = pd.DataFrame([{
        "Name": name,
        "Height_cm": height,
        "Chest_cm": measurements["chest_cm"],
        "Suggested_Size": size
    }])
    
    try:
        existing = pd.read_csv("profiles.csv")
        profile_data = pd.concat([existing, profile_data], ignore_index=True)
    except FileNotFoundError:
        pass
    
    profile_data.to_csv("profiles.csv", index=False)
    st.success("Customer profile saved!")