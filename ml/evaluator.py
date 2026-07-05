"""
AI Resume Review Engine
CareerPilot AI v2.0
"""

from typing import List


def review_resume(
    score: int,
    skills: List[str],
    suggestions: List[str],
    predicted_role: str,
    confidence: float,
):
    """
    Generate recruiter-style resume feedback.
    """

    strengths = []

    weaknesses = []

    recommendations = []

    # -----------------------
    # Score Analysis
    # -----------------------

    if score >= 90:
        strengths.append("Excellent overall resume quality.")

    elif score >= 75:
        strengths.append("Good resume foundation.")

    else:
        weaknesses.append(
            "Resume needs significant improvement."
        )

    # -----------------------
    # Skill Analysis
    # -----------------------

    if len(skills) >= 8:
        strengths.append(
            "Strong technical skillset."
        )

    elif len(skills) >= 5:
        strengths.append(
            "Good technical exposure."
        )

    else:
        weaknesses.append(
            "Very few technical skills detected."
        )

    # -----------------------
    # Career Prediction
    # -----------------------

    if confidence >= 0.90:
        strengths.append(
            f"Profile strongly matches {predicted_role}."
        )

    elif confidence >= 0.70:
        strengths.append(
            f"Reasonable alignment with {predicted_role}."
        )

    else:
        weaknesses.append(
            "Career prediction confidence is low."
        )

    # -----------------------
    # Suggestions
    # -----------------------

    for item in suggestions:
        recommendations.append(item)

    # -----------------------
    # General Advice
    # -----------------------

    recommendations.extend([
        "Add measurable achievements.",
        "Keep resume to one page.",
        "Use action verbs.",
        "Include GitHub projects.",
        "Include LinkedIn profile."
    ])

    return {

        "strengths": strengths,

        "weaknesses": weaknesses,

        "recommendations": list(
            dict.fromkeys(recommendations)
        )
    }