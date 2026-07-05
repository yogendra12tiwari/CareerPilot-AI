import streamlit as st

from services.career_coach import career_coach

st.set_page_config(
    page_title="Career Coach",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Career Coach")

if "resume_score" not in st.session_state:

    st.warning(
        "Please analyze a resume first."
    )

    st.stop()

advice = career_coach.generate_advice(

    resume_score=st.session_state["resume_score"],

    career_score=st.session_state["career_score"],

    predicted_role=st.session_state["predicted_role"],

    missing_skills=st.session_state["missing_skills"],

    suggestions=st.session_state["suggestions"]

)

st.subheader("🎯 Personalized Career Advice")

for item in advice:

    st.info(item)

st.markdown("---")

st.success(
    "Keep improving consistently. You're on the right path!"
)