import streamlit as st
import base64
import os  # for a simple existence check (optional)

# ---- PAGE CONFIG sabse pehle ----
st.set_page_config(
    page_title="Cloud Sales Forecasting",
    page_icon="☁",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---- Background function ----
def add_bg_from_local(image_file):
    # Optional: guard against missing files
    if not os.path.exists(image_file):
        return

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
            text-shadow: 1px 1px 4px rgba(0,0,0,0.7);  /* NEW: shadow for contrast */
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

add_bg_from_local("assets/home_bg.jpeg")

# ---- Navigation ----
nav = st.columns([1, 1, 1, 6])
with nav[0]:
    st.page_link("streamlit_app.py", label="🏠 Home", use_container_width=True)
with nav[1]:
    st.page_link("pages/1_Predict.py", label="⚙️ Predict", use_container_width=True)
with nav[2]:
    st.page_link("pages/2_Result.py", label="📊 Results", use_container_width=True)
with nav[3]:
    st.page_link("pages/3_Feedback.py", label="✉️ Feedback", use_container_width=True)

# ---- Title ----
st.markdown(
    "<h1 style='text-align:center;'>☁ Cloud Sales Forecasting</h1>"
    "<p style='text-align:center;'>Predict revenue with ML + explore insights.</p>",
    unsafe_allow_html=True
)

# ---- Two columns ----
left, right = st.columns([7, 5])
with left:
    st.markdown("""
    <div>
        <h2>Why this app?</h2>
        <ul>
            <li>Instant revenue prediction</li>
            <li>Interactive analytics charts</li>
            <li>Feedback system</li>
        </ul>
        <p><b>Tip:</b> Start with <i>Predict</i> page.</p>
    </div>
    """, unsafe_allow_html=True)

with right:
    st.markdown("""
    <div style="
        background: rgba(255, 255, 255, 0.8);
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 6px 16px rgba(0,0,0,0.2);
        color: black;
    ">
        <h3>✨ Key Highlights</h3>
        <ul>
            <li>Clean & modern UI</li>
            <li>Customizable backgrounds</li>
            <li>Seamless navigation</li>
            <li>Optimized for clarity</li>
        </ul>
        <p style="font-size:14px; color:#333;">Use the left panel to explore prediction & analytics.</p>
    </div>
    """, unsafe_allow_html=True)

# ---- Footer ----
st.markdown(
    "<div style='text-align:center; margin-top: 2rem;'>"
    "Made by <b>Team 34</b> • Powered by scikit-learn • Built with Streamlit"
    "</div>",
    unsafe_allow_html=True
)