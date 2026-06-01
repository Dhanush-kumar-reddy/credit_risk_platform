import streamlit as st

st.set_page_config(
    page_title="Credit Risk Platform",
    page_icon="🏦",
    layout="wide"
)

st.title("🏦 Credit Risk Assessment Platform")

st.markdown("""
### Project Components

- Credit Risk Prediction
- Risk Banding
- Business Rules Engine
- Explainability
- Portfolio Analytics
- SQL Analytics
- Natural Language Querying
""")

st.success(
    "Use the sidebar to navigate between modules."
)