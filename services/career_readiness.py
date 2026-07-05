"""
Career Readiness Service
CareerPilot AI
"""


class CareerReadinessService:

    def calculate(
        self,
        resume_score,
        skills,
        projects,
        missing_skills,
    ):

        score = 0

        # Resume
        score += resume_score * 0.40

        # Skills
        skill_score = min(len(skills) * 5, 30)

        score += skill_score

        # Projects
        project_score = min(projects * 5, 20)

        score += project_score

        # Missing Skills Penalty
        score -= len(missing_skills) * 2

        score = max(0, min(100, round(score)))

        return score


career_readiness = CareerReadinessService()