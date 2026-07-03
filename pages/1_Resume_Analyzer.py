import os
import streamlit as st

from utils.parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.resume_scorer import calculate_resume_score
from utils.skill_gap import find_skill_gap
from models.predict import predict_role

# --------------------------------------------------
# Page Title
# --------------------------------------------------

st.title("📄 Resume Analyzer")

st.write("Upload your resume to analyze skills, score your resume, and predict your career role.")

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

    # Save Resume
    save_path = os.path.join(
        "data",
        "resumes",
        uploaded_file.name
    )

    with open(save_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    st.success("✅ Resume Uploaded Successfully!")

    # Extract Resume Text
    text = extract_text_from_pdf(save_path)

    # Extract Skills
    skills = extract_skills(text)

    # Resume Score
    score, suggestions = calculate_resume_score(
        text,
        skills
    )

    # Career Prediction
    skills_text = " ".join(skills)

    predicted_role, confidence = predict_role(skills_text)

    # Skill Gap Analysis
    matched_skills, missing_skills = find_skill_gap(
        predicted_role,
        skills
    )

    # ==================================================
    # Resume Score
    # ==================================================

    st.markdown("## 📊 Resume Score")

    st.progress(score / 100)

    st.metric(
        "Overall Score",
        f"{score}/100"
    )

    st.markdown("---")

    # ==================================================
    # Career Prediction
    # ==================================================

    st.markdown("## 🤖 Career Prediction")

    st.success(predicted_role)

    st.metric(
        "Prediction Confidence",
        f"{confidence * 100:.2f}%"
    )

    st.markdown("---")

    # ==================================================
    # Matching Skills
    # ==================================================

    st.markdown("## ✅ Matching Skills")

    if matched_skills:

        cols = st.columns(4)

        for index, skill in enumerate(matched_skills):
            cols[index % 4].success(skill)

    else:
        st.info("No matching skills found.")

    st.markdown("---")

    # ==================================================
    # Missing Skills
    # ==================================================

    st.markdown("## ❌ Missing Skills")

    if missing_skills:

        cols = st.columns(4)

        for index, skill in enumerate(missing_skills):
            cols[index % 4].error(skill)

    else:
        st.success("Excellent! You already have all required skills.")

    st.markdown("---")

    # ==================================================
    # All Skills Detected
    # ==================================================

    st.markdown("## 🎯 Skills Detected")

    if skills:

        cols = st.columns(4)

        for index, skill in enumerate(skills):
            cols[index % 4].success(skill)

    else:
        st.warning("No skills detected.")

    st.markdown("---")

    # ==================================================
    # Resume Improvement Suggestions
    # ==================================================

    st.markdown("## 💡 Resume Suggestions")

    if suggestions:

        for suggestion in suggestions:
            st.warning(suggestion)

    else:
        st.success("Excellent Resume! No major improvements required.")

    st.markdown("---")

    # ==================================================
    # Resume Preview
    # ==================================================

    with st.expander("📄 View Extracted Resume Text"):

        st.text_area(
            "Resume Text",
            text,
            height=350
        )