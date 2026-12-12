
def analyze_skill_gap(student_skills, required_skills):

    gaps = []

    for skill, required_level in required_skills.items():

        current_level = student_skills.get(skill, 0)

        difference = max(0, required_level - current_level)

        if difference > 0:

            if difference >= 50:
                priority = "High"

            elif difference >= 25:
                priority = "Medium"

            else:
                priority = "Low"

            gaps.append({
                "skill": skill,
                "current_level": current_level,
                "required_level": required_level,
                "gap": difference,
                "priority": priority
            })

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    gaps.sort(
        key=lambda x: (
            priority_order[x["priority"]],
            -x["gap"]
        )
    )

    return gaps
