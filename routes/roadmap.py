
from flask import Blueprint, render_template
from flask_login import login_required, current_user

from database.db_connection import db, Skill, StudentSkill

roadmap_bp = Blueprint("roadmap", __name__)


@roadmap_bp.route("/roadmap")
@login_required
def learning_roadmap():

    records = db.session.query(
        Skill.skill_name,
        StudentSkill.proficiency
    ).join(
        StudentSkill,
        Skill.skill_id == StudentSkill.skill_id
    ).filter(
        StudentSkill.user_id == current_user.user_id
    ).all()

    student_skills = {
        name: level for name, level in records
    }

    target_skills = {
        "Python": 85,
        "Machine Learning": 80,
        "SQL": 75,
        "Deep Learning": 70,
        "Scikit-learn": 75,
        "Pandas": 80
    }

    roadmap = []

    for skill, target in target_skills.items():

        current = student_skills.get(skill, 0)

        if current < target:

            roadmap.append({
                "skill": skill,
                "current": current,
                "target": target,
                "gap": target - current,
                "status": "Learn" if current == 0 else "Improve"
            })

    roadmap.sort(
        key=lambda x: x["gap"],
        reverse=True
    )

    return render_template(
        "roadmap.html",
        roadmap=roadmap
    )
