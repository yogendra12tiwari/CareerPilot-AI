import streamlit as st

st.title("🏠 Welcome to CareerPilot AI")

st.write(
"""
CareerPilot AI helps students:

✅ Analyze Resume

✅ Predict Career

✅ Improve Skills

✅ Generate Learning Roadmap

✅ Recommend Projects

✅ Prepare for Interviews
"""
)

col1,col2,col3=st.columns(3)

col1.metric("Modules","8")

col2.metric("ML Models","1")

col3.metric("AI Features","6")

st.markdown("---")

st.subheader("🚀 Quick Start")

st.write("""
1. Upload Resume

2. Analyze Resume

3. View Career Prediction

4. Follow Roadmap

5. Build Recommended Projects
""")