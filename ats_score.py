import re


def extract_skills(text, skills_list):
    """
    Extract matching skills from text.
    """

    found_skills = []

    text = text.lower()

    for skill in skills_list:

        if re.search(r"\b" + re.escape(skill.lower()) + r"\b", text):
            found_skills.append(skill)

    return list(set(found_skills))


def calculate_ats_score(resume_skills, jd_skills):
    """
    Calculate ATS Score.
    """

    resume_set = set(skill.lower() for skill in resume_skills)
    jd_set = set(skill.lower() for skill in jd_skills)

    matched = resume_set.intersection(jd_set)

    missing = jd_set - resume_set

    if len(jd_set) == 0:
        score = 0
    else:
        score = round((len(matched) / len(jd_set)) * 100)

    return score, list(matched), list(missing)