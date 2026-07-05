import streamlit as st

st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

with open("assets/style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.title("🚀 CareerPilot AI")

st.markdown(
"""
### Your AI Career Mentor

Analyze your resume, predict your career role,
identify skill gaps and generate your personalized roadmap.
"""
)

st.info(
"👈 Choose a module from the sidebar to get started."
)
