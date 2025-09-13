import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import base64

st.set_page_config(page_title="Results", page_icon="📊")

def add_bg_from_local(image_file: str):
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
add_bg_from_local("assets/results_bg.jpeg")

st.title("📊 Results & Analytics")

# Dummy analytics (replace with real data as needed)
months = pd.date_range("2024-01", periods=12, freq="M")
sales = np.random.randint(10000, 50000, len(months))

st.subheader("Monthly Sales Trend")
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(months, sales, marker="o", color="yellow")
ax.set_xlabel("Month")
ax.set_ylabel("Sales ($)")
ax.set_title("Sales over Time")
st.pyplot(fig)

st.subheader("Insights")
st.write("""
- January and June showed peak sales.  
- Marketing correlated strongly with Q2 revenue.  
- Cloud costs remained stable but may need optimization.
""")