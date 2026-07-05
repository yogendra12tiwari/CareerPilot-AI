from services.career_readiness import career_readiness
from services.analytics_service import analytics_service


def calculate_dashboard(
    resume_score,
    skills,
    projects,
    missing_skills,
):

    career_score = career_readiness.calculate(
        resume_score,
        skills,
        projects,
        missing_skills,
    )

    dashboard = analytics_service.generate_dashboard(
        resume_score,
        career_score,
        skills,
        missing_skills,
        projects,
    )

    return career_score, dashboard