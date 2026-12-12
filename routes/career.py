
import os
import pymysql

from dotenv import load_dotenv
from flask import Blueprint, render_template
from flask_login import login_required, current_user

load_dotenv()

career_bp = Blueprint("career", __name__)

from models.skill_matcher import calculate_skill_match


CAREER_DATABASE = {

    "Python Developer": {
        "Python": {"level": 80, "weight": 3},
        "Django": {"level": 60, "weight": 2},
        "Flask": {"level": 60, "weight": 2},
        "MySQL": {"level": 70, "weight": 2},
        "Git": {"level": 50, "weight": 1}
    },

    "Machine Learning Engineer": {
        "Python": {"level": 85, "weight": 3},
        "Machine Learning": {"level": 80, "weight": 3},
        "NumPy": {"level": 70, "weight": 2},
        "Pandas": {"level": 70, "weight": 2},
        "Scikit-learn": {"level": 80, "weight": 3},
        "Deep Learning": {"level": 60, "weight": 2}
    },

    "Full Stack Developer": {
        "HTML": {"level": 80, "weight": 2},
        "CSS": {"level": 80, "weight": 2},
        "JavaScript": {"level": 85, "weight": 3},
        "React": {"level": 70, "weight": 2},
        "Node.js": {"level": 70, "weight": 2},
        "MySQL": {"level": 70, "weight": 2}
    },

    "Data Scientist": {
        "Python": {"level": 85, "weight": 3},
        "Pandas": {"level": 85, "weight": 3},
        "NumPy": {"level": 80, "weight": 2},
        "Machine Learning": {"level": 80, "weight": 3},
        "SQL": {"level": 75, "weight": 2}
    },

    "Backend Developer": {
        "Python": {"level": 80, "weight": 3},
        "Flask": {"level": 75, "weight": 2},
        "Django": {"level": 70, "weight": 2},
        "MySQL": {"level": 80, "weight": 3},
        "Git": {"level": 60, "weight": 1}
    }
}


def recommend_careers(student_skills):

    recommendations = []

    for career, requirements in CAREER_DATABASE.items():

        result = calculate_skill_match(
            student_skills,
            requirements
        )

        recommendations.append({
            "career": career,
            "match": result["match_percentage"],
            "missing_skills": result["missing_skills"]
        })

    recommendations.sort(
        key=lambda x: x["match"],
        reverse=True
    )

    return recommendations


if __name__ == "__main__":

    student = {
        "Python": 85,
        "Machine Learning": 70,
        "NumPy": 80,
        "Pandas": 75
    }

    for career in recommend_careers(student):
        print(career)

def get_db_connection():

    return pymysql.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "skillgraph_ai"),
        port=int(os.getenv("DB_PORT", "3306")),
        cursorclass=pymysql.cursors.DictCursor
    )


@career_bp.route("/career-prediction")
@login_required
def career_prediction():

    connection = get_db_connection()

    try:
        with connection.cursor() as cursor:

            # Get logged-in student's skills
            cursor.execute("""
                SELECT
                    s.skill_name,
                    ss.proficiency
                FROM student_skills ss
                JOIN skills s
                    ON ss.skill_id = s.skill_id
                WHERE ss.user_id = %s
            """, (current_user.user_id,))

            rows = cursor.fetchall()

            student_skills = {
                row["skill_name"]: float(row["proficiency"])
                for row in rows
            }

            if not student_skills:
                return render_template(
                    "career_prediction.html",
                    recommendations=[],
                    student_skills={}
                )

            # Use your existing recommendation engine
            recommendations = recommend_careers(student_skills)

            return render_template(
                "career_prediction.html",
                recommendations=recommendations,
                student_skills=student_skills
            )

    finally:
        connection.close()
