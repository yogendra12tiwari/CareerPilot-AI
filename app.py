import os
import streamlit as st

from utils.parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills

# -----------------------
# Page Config
# -----------------------
st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 CareerPilot AI")
st.markdown("---")

st.header("📄 Resume Upload")

uploaded_file = st.file_uploader(
    "Upload your Resume (PDF)",
    type=["pdf"]
)

if uploaded_file is not None:

    save_path = os.path.join(
        "data",
        "resumes",
        uploaded_file.name
    )

    with open(save_path, "wb") as file:
        file.write(uploaded_file.getbuffer())

    st.success("✅ Resume Uploaded Successfully!")

    text = extract_text_from_pdf(save_path)
    skills = extract_skills(text)

    st.subheader("📄 Extracted Resume Text")

    st.text_area(
        "Resume Content",
        text,
        height=350
    )

    st.markdown("---")

    st.subheader("🎯 Skills Detected")

    if skills:

        cols = st.columns(4)

        for index, skill in enumerate(skills):
            cols[index % 4].success(skill)

    else:
        st.warning("No skills detected.")
