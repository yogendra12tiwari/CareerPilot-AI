from services.resume_review import reviewer


def analyze_resume(
    score,
    skills,
    suggestions,
    predicted_role,
    confidence,
):

    return reviewer.review(
        score=score,
        skills=skills,
        suggestions=suggestions,
        predicted_role=predicted_role,
        confidence=confidence,
    )