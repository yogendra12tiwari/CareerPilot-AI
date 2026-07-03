import re

# Skills we consider important
REQUIRED_SKILLS = [
    "Python",
    "SQL",
    "Machine Learning",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Git",
    "GitHub",
    "Docker",
    "FastAPI"
]


def calculate_resume_score(text: str, detected_skills: list):

    score = 0
    suggestions = []

    # -------------------------
    # Skills Score (50 Marks)
    # -------------------------

    skill_score = min(len(detected_skills) * 5, 50)
    score += skill_score

    # -------------------------
    # GitHub (10)
    # -------------------------

    if "github.com" in text.lower():
        score += 10
    else:
        suggestions.append("Add GitHub Profile")

    # -------------------------
    # LinkedIn (10)
    # -------------------------

    if "linkedin.com" in text.lower():
        score += 10
    else:
        suggestions.append("Add LinkedIn Profile")

    # -------------------------
    # Projects (10)
    # -------------------------

    if "project" in text.lower():
        score += 10
    else:
        suggestions.append("Mention Your Projects")

    # -------------------------
    # Certifications (10)
    # -------------------------

    if "certification" in text.lower() or "certificate" in text.lower():
        score += 10
    else:
        suggestions.append("Add Certifications")

    # -------------------------
    # Email (5)
    # -------------------------

    if re.search(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text):
        score += 5

    # -------------------------
    # Phone (5)
    # -------------------------

    if re.search(r"\d{10}", text):
        score += 5

    score = min(score, 100)

    return score, suggestions