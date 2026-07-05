import os
import streamlit as st

from utils.parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from utils.resume_scorer import calculate_resume_score
from utils.skill_gap import find_skill_gap
from utils.roadmap_generator import generate_roadmap
from utils.project_recommender import recommend_projects
from models.predict import predict_role
from utils.resume_analyzer import analyze_resume
from utils.dashboard import calculate_dashboard
from utils.charts import (
    career_gauge,
    skills_chart,
    missing_skills_chart,
)
from utils.pdf_generator import generate_pdf
from utils.history import save_history
from utils.resume_entities import (
    extract_email,
    extract_phone,
    extract_github,
    extract_linkedin
)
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

    email = extract_email(text)

    phone = extract_phone(text)

    github = extract_github(text)

    linkedin = extract_linkedin(text)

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

    career_score, dashboard = calculate_dashboard(
        resume_score=score,
        skills=skills,
        projects=len(projects),
        missing_skills=missing_skills
    )

    review = analyze_resume(
        score,
        skills,
        suggestions,
        predicted_role,
        confidence
    )
    save_history({

    "resume_score": score,

    "career_score": career_score,

    "predicted_role": predicted_role,

    "confidence": confidence,

    "skills": skills,

    "missing_skills": missing_skills

    })
    # ==========================================
    # Store Results for Dashboard
    # ==========================================

    st.session_state["resume_score"] = score
    st.session_state["career_score"] = career_score
    st.session_state["predicted_role"] = predicted_role
    st.session_state["confidence"] = confidence

    st.session_state["skills"] = skills
    st.session_state["missing_skills"] = missing_skills
    st.session_state["projects"] = projects
    st.session_state["roadmap"] = roadmap
    st.session_state["review"] = review
    st.session_state["suggestions"] = suggestions
    st.session_state["email"] = email
    st.session_state["phone"] = phone
    st.session_state["github"] = github
    st.session_state["linkedin"] = linkedin
    
    #==================================================
    #CAREER DASHBOARD
    #==================================================

    st.markdown("# 🚀 Career Dashboard")

    metric1, metric2, metric3, metric4 = st.columns(4)

    with metric1:
        st.metric(
            "📊 Resume Score",
            f"{score}/100"
        )

    with metric2:
        st.metric(
            "🚀 Career Readiness",
            f"{career_score}%"
        )

    with metric3:
        st.metric(
            "🤖 Career Role",
            predicted_role
        )

    with metric4:
        st.metric(
            "🎯 Confidence",
            f"{confidence*100:.1f}%"
        )

    st.progress(career_score / 100)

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

    #===================================================
    st.markdown("---")

    st.subheader("🧠 AI Resume Review")

    left, right = st.columns(2)

    with left:

        st.markdown("### ✅ Strengths")

        for item in review["strengths"]:
            st.success(item)

    with right:

        st.markdown("### ⚠️ Weaknesses")

        if review["weaknesses"]:

            for item in review["weaknesses"]:
                st.warning(item)

        else:

            st.success(
                "No major weaknesses detected."
            )

    st.markdown("### 🚀 Recruiter Recommendations")

    for item in review["recommendations"]:
        st.info(item)

    # ==================================================
    # RESUME SUGGESTIONS
    # ==================================================

    st.markdown("---")

    st.subheader("👤 Candidate Information")

    col1, col2 = st.columns(2)

    with col1:

        st.write("**Email**")

        st.success(email)

        st.write("**Phone**")

        st.success(phone)

    with col2:

        st.write("**GitHub**")

        st.success(github)

        st.write("**LinkedIn**")

        st.success(linkedin)
    #========================================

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
    st.markdown("---")

    pdf_path = "reports/career_report.pdf"

    generate_pdf(
        filename=pdf_path,
        score=score,
        career_score=career_score,
        predicted_role=predicted_role,
        confidence=confidence,
        skills=skills,
        missing_skills=missing_skills,
        roadmap=roadmap,
    )

    with open(pdf_path, "rb") as pdf_file:

        st.download_button(
            label="📄 Download Career Report",
            data=pdf_file,
            file_name="CareerPilot_Report.pdf",
            mime="application/pdf"
        )