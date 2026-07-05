class AnalyticsService:

    def generate_dashboard(
        self,
        resume_score,
        career_score,
        skills,
        missing_skills,
        projects,
    ):

        return {

            "resume_score": resume_score,

            "career_score": career_score,

            "skill_count": len(skills),

            "missing_skill_count": len(missing_skills),

            "project_count": projects,

            "skills": skills,

            "missing_skills": missing_skills

        }


analytics_service = AnalyticsService()