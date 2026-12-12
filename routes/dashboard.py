
from flask import Blueprint, render_template
from flask_login import login_required, current_user

from database.db_connection import (
    db,
    StudentSkill,
    Skill,
    CareerRole,
    LearningProgress
)

dashboard = Blueprint("dashboard", __name__)


@dashboard.route("/dashboard")
@login_required
def home():

    user_id = current_user.user_id

    # Total student skills
    total_skills = StudentSkill.query.filter_by(
        user_id=user_id
    ).count()

    # Fetch student skills
    student_skills = (
        db.session.query(Skill, StudentSkill)
        .join(StudentSkill, Skill.skill_id == StudentSkill.skill_id)
        .filter(StudentSkill.user_id == user_id)
        .all()
    )

    # Learning progress
    total_progress = LearningProgress.query.filter_by(
        user_id=user_id
    ).count()

    completed_progress = LearningProgress.query.filter_by(
        user_id=user_id,
        status="Completed"
    ).count()

    if total_progress > 0:
        learning_progress = round(
            (completed_progress / total_progress) * 100
        )
    else:
        learning_progress = 0

    # Available career paths
    total_careers = CareerRole.query.count()

    # Career match will be calculated after defining
    # the proficiency and required-level scales.
    career_match = None

    return render_template(
        "dashboard.html",
        user=current_user,
        total_skills=total_skills,
        student_skills=student_skills,
        learning_progress=learning_progress,
        completed_progress=completed_progress,
        total_progress=total_progress,
        total_careers=total_careers,
        career_match=career_match
    )
