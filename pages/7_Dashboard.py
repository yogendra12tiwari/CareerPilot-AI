import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

st.set_page_config(
    page_title="Career Dashboard",
    page_icon="📊",
    layout="wide"
)

# -----------------------------
# Load Data from Session State
# -----------------------------

resume_score = st.session_state.get("resume_score", 0)

career_readiness = st.session_state.get("career_score", 0)

predicted_role = st.session_state.get(
    "predicted_role",
    "Not Available"
)

confidence = st.session_state.get(
    "confidence",
    0
)

skills = st.session_state.get(
    "skills",
    []
)

missing_skills = st.session_state.get(
    "missing_skills",
    []
)

projects = st.session_state.get(
    "projects",
    []
)

skill_count = len(skills)

project_count = len(projects)

# -----------------------------
# Dashboard Header
# -----------------------------

st.title("📊 Career Dashboard")

st.caption(
    "Track your AI/ML career readiness and skill growth."
)

st.markdown("---")

# -----------------------------
# KPI Cards
# -----------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Resume Score", f"{resume_score}/100")

with col2:
    st.metric("Career Readiness", f"{career_readiness}%")

with col3:
    st.metric(
        "Career Role",
        predicted_role
    )

with col4:
    st.metric(
        "Confidence",
        f"{confidence*100:.1f}%"
    )

st.progress(career_readiness / 100)

st.markdown("---")

# -----------------------------
# Gauge Chart
# -----------------------------

gauge = go.Figure(
    go.Indicator(
        mode="gauge+number",
        value=career_readiness,
        title={"text": "Career Readiness"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#2563EB"},
            "steps": [
                {"range": [0, 40], "color": "#FCA5A5"},
                {"range": [40, 70], "color": "#FCD34D"},
                {"range": [70, 100], "color": "#86EFAC"}
            ]
        }
    )
)

gauge.update_layout(height=350)

# -----------------------------
# Skills Pie Chart
# -----------------------------

pie = px.pie(
    names=skills,
    values=[1] * len(skills),
    title="Detected Skills"
)

pie.update_layout(height=350)

left, right = st.columns(2)

with left:
    st.plotly_chart(gauge, use_container_width=True)

with right:
    st.plotly_chart(pie, use_container_width=True)

# -----------------------------
# Missing Skills Chart
# -----------------------------

if missing_skills:

    df_missing = pd.DataFrame({
        "Skill": missing_skills,
        "Priority": [1] * len(missing_skills)
    })

    bar = px.bar(
        df_missing,
        x="Skill",
        y="Priority",
        title="Missing Skills"
    )

    bar.update_layout(
        height=400,
        xaxis_title="Skill",
        yaxis_title="Priority"
    )

    st.plotly_chart(
        bar,
        use_container_width=True
    )

else:

    st.success("🎉 No Missing Skills Found!")


#-----------------------
st.markdown("---")

left, right = st.columns(2)

with left:

    st.subheader("Detected Skills")

    for skill in skills:

        st.success(skill)

with right:

    st.subheader("Missing Skills")

    for skill in missing_skills:

        st.error(skill)

# -----------------------------
# AI Insights
# -----------------------------

st.markdown("---")

st.subheader("🤖 AI Career Insights")

if resume_score >= 85:
    st.success("Excellent resume quality.")
elif resume_score >= 70:
    st.info("Good resume with room for improvement.")
else:
    st.warning("Resume needs significant improvement.")

if len(missing_skills) > 0:

    st.warning(
        f"Focus on learning: {', '.join(missing_skills)}"
    )

else:

    st.success(
        "No critical skill gaps detected."
    )

# -----------------------------
# Weekly Progress
# -----------------------------

st.markdown("---")

st.subheader("📅 Weekly Learning Progress")

weeks = [
    "Week 1",
    "Week 2",
    "Week 3",
    "Week 4"
]

progress = [100, 80, 60, 20]

progress_chart = px.line(
    x=weeks,
    y=progress,
    markers=True,
    title="Learning Progress"
)

st.plotly_chart(
    progress_chart,
    use_container_width=True
)

st.success("🎉 Dashboard Loaded Successfully")