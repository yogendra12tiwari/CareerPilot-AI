from pathlib import Path


def load_skills():

    skill_file = Path("data/skills/skills.txt")

    with open(skill_file, "r", encoding="utf-8") as file:
        skills = [line.strip() for line in file]

    return skills


def extract_skills(text):

    skills = load_skills()

    found_skills = []

    text = text.lower()

    for skill in skills:

        if skill.lower() in text:

            found_skills.append(skill)

    return sorted(list(set(found_skills)))