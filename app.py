import streamlit as st # used to build the app UI (buttons, inputs, text)
import numpy as np # used to handle numbers (arrays)
import pickle # used to load the trained model
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")

try:
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
except FileNotFoundError:
    st.error(f"Could not find model.pkl at {MODEL_PATH}. Please add model.pkl to the repo root.")
    st.stop()
except Exception as e:
    st.error(f"Error loading model.pkl: {e}")
    st.stop()

st.title("Rental Price Producer")

sqft = st.number_input("Enter Square Feet")
bath = st.number_input("Enter Bathrooms")
bhk = st.number_input("Enter BHK")

if st.button("Predict Price"):
    input_data = np.array([[sqft, bath, bhk]])
    # Model expects input like: [[sqft, bath, bhk]]
    # Example: [[1000, 2, 2]] -> So we convert inputs into NumPy array and reshape it to match the model's expected input format

    prediction = model.predict(input_data)
    st.success(f"Estimated Price: ₹ {prediction[0]:,.2f}") # or st.write("Price:", prediction[0])