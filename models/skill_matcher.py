
def calculate_skill_match(student_skills, required_skills):

    # Normalize student skill names
    normalized_skills = {
        str(skill).strip().lower(): float(level)
        for skill, level in student_skills.items()
    }

    total_weight = 0
    achieved_weight = 0
    missing_skills = []
    matched_skills = []

    for skill, details in required_skills.items():

        skill_key = skill.strip().lower()

        required_level = float(details["level"])
        weight = float(details["weight"])

        if required_level <= 0 or weight <= 0:
            continue

        total_weight += weight

        student_level = max(
            0,
            min(normalized_skills.get(skill_key, 0), 100)
        )

        achieved = min(student_level / required_level, 1.0)

        achieved_weight += achieved * weight

        if student_level >= required_level:
            matched_skills.append({
                "skill": skill,
                "current": student_level,
                "required": required_level
            })
        else:
            missing_skills.append({
                "skill": skill,
                "current": student_level,
                "required": required_level,
                "gap": round(required_level - student_level, 2)
            })

    score = (
        achieved_weight / total_weight * 100
        if total_weight > 0 else 0
    )

    return {
        "match_percentage": round(score, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }

