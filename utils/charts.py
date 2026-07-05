import plotly.graph_objects as go
import plotly.express as px


# ---------------------------------------
# Career Readiness Gauge
# ---------------------------------------

def career_gauge(score):

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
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

    fig.update_layout(height=350)

    return fig


# ---------------------------------------
# Skills Pie Chart
# ---------------------------------------

def skills_chart(skills):

    if len(skills) == 0:
        return None

    values = [1] * len(skills)

    fig = px.pie(
        names=skills,
        values=values,
        title="Detected Skills"
    )

    fig.update_layout(height=450)

    return fig


# ---------------------------------------
# Missing Skills Chart
# ---------------------------------------

def missing_skills_chart(missing):

    if len(missing) == 0:
        return None

    values = [1] * len(missing)

    fig = px.bar(
        x=missing,
        y=values,
        title="Missing Skills"
    )

    fig.update_layout(
        xaxis_title="Skills",
        yaxis_title="Priority",
        height=450
    )

    return fig
def readiness_breakdown(resume_score, career_score):

    fig = px.bar(

        x=["Resume", "Career"],

        y=[resume_score, career_score],

        title="Readiness Breakdown"

    )

    fig.update_layout(height=400)

    return fig