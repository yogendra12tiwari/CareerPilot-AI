import os
import streamlit as st

from utils.parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.resume_scorer import calculate_resume_score
from utils.skill_gap import find_skill_gap
from utils.roadmap_generator import generate_roadmap
from utils.project_recommender import recommend_projects
from models.predict import predict_role

# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Resume Analyzer")
st.write("Upload your resume and get an AI-powered career analysis.")

st.markdown("---")

# --------------------------------------------------
# Resume Upload
# --------------------------------------------------

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

# --------------------------------------------------
# Process Resume
# --------------------------------------------------

if uploaded_file is not None:

    save_path = os.path.join(
        "data",
        "resumes",
        uploaded_file.name
    )

    with open(save_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    st.success("✅ Resume Uploaded Successfully!")

    # --------------------------------------------------
    # Extract Resume Text
    # --------------------------------------------------

    text = extract_text_from_pdf(save_path)

    # --------------------------------------------------
    # Skill Extraction
    # --------------------------------------------------

    skills = extract_skills(text)

    # --------------------------------------------------
    # Resume Score
    # --------------------------------------------------

    score, suggestions = calculate_resume_score(
        text,
        skills
    )

    # --------------------------------------------------
    # Career Prediction
    # --------------------------------------------------

    skills_text = " ".join(skills)

    predicted_role, confidence = predict_role(skills_text)

    # --------------------------------------------------
    # Skill Gap Analysis
    # --------------------------------------------------

    matched_skills, missing_skills = find_skill_gap(
        predicted_role,
        skills
    )

    # --------------------------------------------------
    # Learning Roadmap
    # --------------------------------------------------

    roadmap = generate_roadmap(predicted_role)

    # --------------------------------------------------
    # Project Recommendation
    # --------------------------------------------------

    projects = recommend_projects(predicted_role)

    # ==================================================
    # TOP DASHBOARD
    # ==================================================

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "📊 Resume Score",
            f"{score}/100"
        )

    with col2:
        st.metric(
            "🤖 Predicted Role",
            predicted_role
        )

    with col3:
        st.metric(
            "🎯 Confidence",
            f"{confidence*100:.2f}%"
        )

    st.progress(score / 100)

    st.markdown("---")

    # ==================================================
    # SKILLS
    # ==================================================

    left, right = st.columns(2)

    with left:

        st.subheader("✅ Matching Skills")

        if matched_skills:

            for skill in matched_skills:
                st.success(skill)

        else:
            st.info("No matching skills found.")

    with right:

        st.subheader("❌ Missing Skills")

        if missing_skills:

            for skill in missing_skills:
                st.error(skill)

        else:
            st.success("No missing skills!")

    st.markdown("---")

    # ==================================================
    # DETECTED SKILLS
    # ==================================================

    st.subheader("🎯 Detected Skills")

    if skills:

        cols = st.columns(4)

        for index, skill in enumerate(skills):
            cols[index % 4].success(skill)

    else:

        st.warning("No skills detected.")

    st.markdown("---")

    # ==================================================
    # LEARNING ROADMAP
    # ==================================================

    st.subheader("📚 Personalized Learning Roadmap")

    for week, topic in enumerate(roadmap, start=1):
        st.info(f"Week {week}: {topic}")

    st.markdown("---")

    # ==================================================
    # PROJECT RECOMMENDATIONS
    # ==================================================

    st.subheader("🚀 Recommended Projects")

    if projects:

        for project in projects:

            with st.expander(project["title"]):

                st.write(f"**Difficulty:** {project['difficulty']}")

                st.write(f"**Duration:** {project['duration']}")

                st.write(
                    "**Skills Required:** " +
                    ", ".join(project["skills"])
                )

    else:

        st.info("No recommendations available.")

    st.markdown("---")

    # ==================================================
    # RESUME SUGGESTIONS
    # ==================================================

    st.subheader("💡 Resume Suggestions")

    if suggestions:

        for suggestion in suggestions:
            st.warning(suggestion)

    else:

        st.success("Excellent Resume!")

    st.markdown("---")

    # ==================================================
    # RESUME PREVIEW
    # ==================================================

    with st.expander("📄 View Extracted Resume"):

        st.text_area(
            "Resume Text",
            text,
            height=400
        )