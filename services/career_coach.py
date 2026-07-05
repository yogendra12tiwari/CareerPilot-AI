class CareerCoach:

    def generate_advice(
        self,
        resume_score,
        career_score,
        predicted_role,
        missing_skills,
        suggestions,
    ):

        advice = []

        # Resume
        if resume_score >= 85:
            advice.append(
                "Your resume is strong. Focus on building advanced projects."
            )

        elif resume_score >= 70:
            advice.append(
                "Improve your resume by adding measurable achievements."
            )

        else:
            advice.append(
                "Rewrite your resume and improve formatting."
            )

        # Career Readiness
        if career_score < 70:
            advice.append(
                "Increase your career readiness by learning missing skills."
            )

        # Missing Skills
        if missing_skills:

            advice.append(
                f"Priority Skills: {', '.join(missing_skills)}"
            )

        # Resume Suggestions
        advice.extend(suggestions)

        # Career Role Advice
        advice.append(
            f"Keep building projects related to {predicted_role}."
        )

        return advice


career_coach = CareerCoach()