import streamlit as st
import base64

st.set_page_config(page_title="Feedback", page_icon="✉️")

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
add_bg_from_local("assets/feedback_bg.jpeg")

st.title("✉️ Feedback / Issues")

email = st.text_input("Your Email")
rating = st.slider("Rate the app", 1, 5, 3)
comments = st.text_area("Your Feedback")

if st.button("Submit"):
    # Here you could save to a file or database. For now, show a confirmation.
    st.success("✅ Thank you for your feedback!")