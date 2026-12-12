
import os
import pymysql

from dotenv import load_dotenv
from flask import Blueprint, render_template
from flask_login import login_required, current_user

load_dotenv()

analytics_bp = Blueprint("analytics", __name__)


def get_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
        database=os.getenv("DB_NAME", "skillgraph_ai"),
        port=int(os.getenv("DB_PORT", "3306")),
        cursorclass=pymysql.cursors.DictCursor
    )


@analytics_bp.route("/analytics")
@login_required
def analytics_dashboard():

    connection = get_connection()

    try:
        with connection.cursor() as cursor:

            user_id = current_user.id

            # Student skills
            cursor.execute("""
                SELECT s.name AS skill_name,
                       ss.proficiency
                FROM student_skills ss
                JOIN skills s ON ss.skill_id = s.id
                WHERE ss.user_id = %s
            """, (user_id,))

            skills = cursor.fetchall()

            # Learning progress
            cursor.execute("""
                SELECT status, COUNT(*) AS total
                FROM learning_progress
                WHERE user_id = %s
                GROUP BY status
            """, (user_id,))

            progress = cursor.fetchall()

            # Completed learning activities
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM learning_progress
                WHERE user_id = %s
                AND LOWER(status) = 'completed'
            """, (user_id,))

            completed = cursor.fetchone()["total"]

            # Total learning activities
            cursor.execute("""
                SELECT COUNT(*) AS total
                FROM learning_progress
                WHERE user_id = %s
            """, (user_id,))

            total = cursor.fetchone()["total"]

            # Average proficiency
            cursor.execute("""
                SELECT AVG(proficiency) AS average
                FROM student_skills
                WHERE user_id = %s
            """, (user_id,))

            result = cursor.fetchone()
            average = result["average"] or 0

            completion_rate = (
                round((completed / total) * 100, 2)
                if total > 0 else 0
            )

            return render_template(
                "analytics.html",
                skills=skills,
                progress=progress,
                completed=completed,
                total=total,
                average=round(float(average), 2),
                completion_rate=completion_rate
            )

    finally:
        connection.close()
