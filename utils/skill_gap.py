from datasets.skills_library import ROLE_SKILLS


def find_skill_gap(predicted_role, user_skills):

    required_skills = ROLE_SKILLS.get(predicted_role, [])

    user_skill_set = set(skill.lower() for skill in user_skills)

    missing_skills = []

    matched_skills = []

    for skill in required_skills:

        if skill.lower() in user_skill_set:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    return matched_skills, missing_skills