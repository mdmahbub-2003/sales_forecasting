import pickle
import streamlit as st

@st.cache_resource
def load_model():
    try:
        with open("model.pkl", "rb") as f:
            model, encoder = pickle.load(f)
        return model, encoder
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None, None

def safe_predict(model, encoder, df):
    try:
        df["Product"] = encoder.transform(df["Product"])
        pred = model.predict(df)[0]
        return float(pred)
    except Exception as e:
        st.error(f"Prediction error: {e}")
        return None
