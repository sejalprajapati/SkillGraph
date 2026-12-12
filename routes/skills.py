
from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user

from database.db_connection import db, Skill, StudentSkill

skills_bp = Blueprint("skills", __name__)


@skills_bp.route("/skills", methods=["GET", "POST"])
@login_required
def manage_skills():

    if request.method == "POST":

        skill_name = request.form.get("skill_name", "").strip()
        proficiency = request.form.get("proficiency", type=int)

        if not skill_name or proficiency is None:
            flash("Please complete all fields.", "danger")
            return redirect(url_for("skills.manage_skills"))

        if not 1 <= proficiency <= 100:
            flash("Proficiency must be between 1 and 100.", "danger")
            return redirect(url_for("skills.manage_skills"))

        skill = Skill.query.filter_by(
            skill_name=skill_name
        ).first()

        if not skill:
            flash("This skill is not available in the skill database.", "warning")
            return redirect(url_for("skills.manage_skills"))

        existing = StudentSkill.query.filter_by(
            user_id=current_user.user_id,
            skill_id=skill.skill_id
        ).first()

        if existing:
            existing.proficiency = proficiency
            flash("Skill proficiency updated!", "success")
        else:
            new_skill = StudentSkill(
                user_id=current_user.user_id,
                skill_id=skill.skill_id,
                proficiency=proficiency
            )
            db.session.add(new_skill)
            flash("Skill added successfully!", "success")

        db.session.commit()

        return redirect(url_for("skills.manage_skills"))

    student_skills = db.session.query(
        StudentSkill, Skill
    ).join(
        Skill, StudentSkill.skill_id == Skill.skill_id
    ).filter(
        StudentSkill.user_id == current_user.user_id
    ).all()

    available_skills = Skill.query.order_by(
        Skill.skill_name
    ).all()

    return render_template(
        "skills.html",
        student_skills=student_skills,
        available_skills=available_skills
    )


@skills_bp.route("/skills/delete/<int:skill_id>", methods=["POST"])
@login_required
def delete_skill(skill_id):

    student_skill = StudentSkill.query.filter_by(
        user_id=current_user.user_id,
        skill_id=skill_id
    ).first_or_404()

    db.session.delete(student_skill)
    db.session.commit()

    flash("Skill deleted successfully.", "success")

    return redirect(url_for("skills.manage_skills"))
