"""
CareerPilot AI
AI Resume Review Service
"""

from typing import List


class ResumeReviewer:

    def review(
        self,
        score: int,
        skills: List[str],
        suggestions: List[str],
        predicted_role: str,
        confidence: float,
    ):

        strengths = []
        weaknesses = []
        recommendations = []

        # Resume Quality
        if score >= 90:
            strengths.append("Excellent resume quality.")
        elif score >= 75:
            strengths.append("Good resume structure.")
        else:
            weaknesses.append(
                "Resume quality needs improvement."
            )

        # Skill Analysis
        if len(skills) >= 8:
            strengths.append(
                "Strong technical skillset."
            )
        elif len(skills) >= 5:
            strengths.append(
                "Good technical foundation."
            )
        else:
            weaknesses.append(
                "Limited technical skills detected."
            )

        # Career Confidence
        if confidence >= 0.90:
            strengths.append(
                f"Strong match for {predicted_role}."
            )
        else:
            weaknesses.append(
                "Prediction confidence could be improved."
            )

        recommendations.extend(suggestions)

        recommendations.extend([
            "Add measurable achievements.",
            "Include GitHub profile.",
            "Include LinkedIn profile.",
            "Use action verbs.",
            "Keep resume within one page."
        ])

        return {

            "strengths": strengths,

            "weaknesses": weaknesses,

            "recommendations": list(
                dict.fromkeys(recommendations)
            )
        }


reviewer = ResumeReviewer()