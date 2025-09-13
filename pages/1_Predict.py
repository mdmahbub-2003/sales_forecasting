import streamlit as st
import pandas as pd
import base64
from utils import load_model, safe_predict

st.set_page_config(page_title="Predict", page_icon="⚙️")

def add_bg_from_local(image_file: str):
    # Read and encode the image as base64
    with open(image_file, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpeg;base64,{encoded}");
            background-size: cover;
            background-attachment: fixed;
            background-position: center;
        }}
        .stApp::before {{
            content: "";
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background-color: rgba(0,0,0,0.55);
            z-index: -1;
        }}
        h1, h2, h3, h4, h5, h6, p, label, li {{
            color: white !important;
            font-weight: bold;
            text-shadow: 1px 1px 4px rgba(0,0,0,0.7);
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Apply background
add_bg_from_local("assets/predict_bg.jpeg")

st.title("⚙️ Sales Prediction")

# Load model and encoder (adjust if load_model returns different structure)
model, encoder = load_model()

# Use a form for inputs
with st.form("prediction_form"):
    product = st.selectbox("Product", ["A", "B", "C"])
    marketing = st.slider("Marketing Spend", 1000, 50000, 10000, step=500)
    cloud = st.slider("Cloud Infra Cost", 500, 20000, 5000, step=500)
    submitted = st.form_submit_button("Predict Now")

if submitted:
    # Build input DataFrame (ensure column names align with model expectations)
    row = pd.DataFrame([[product, marketing, cloud]],
                       columns=["Product", "MarketingSpend", "CloudInfraCost"])

    # Ensure model/encoder are loaded
    if model is not None and encoder is not None:
        pred = safe_predict(model, encoder, row)
        if pred is not None:
            st.success(f"💰 Predicted Sales: ${pred:,.2f}")
            st.markdown('[➡ View Analytics](pages/2_Result.py)')
        else:
            st.error("⚠️ Prediction failed. Try again.")
    else:
        st.error("⚠️ Model not loaded. Check `utils.load_model`.")