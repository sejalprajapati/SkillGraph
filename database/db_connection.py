<<<<<<< HEAD

=======
>>>>>>> 68bf2f0 (Initial commit - SkillGraph AI)
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()


class User(UserMixin, db.Model):
<<<<<<< HEAD
    __tablename__ = "users"

    user_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now())

    def get_id(self):
        return str(self.user_id)


class Skill(db.Model):
    __tablename__ = "skills"

    skill_id = db.Column(db.Integer, primary_key=True)
    skill_name = db.Column(db.String(100), unique=True, nullable=False)
    category = db.Column(db.String(100))


class StudentSkill(db.Model):
    __tablename__ = "student_skills"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    skill_id = db.Column(db.Integer, db.ForeignKey("skills.skill_id"), nullable=False)
    proficiency = db.Column(db.Integer, nullable=False)


class CareerRole(db.Model):
    __tablename__ = "career_roles"

    role_id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(150), unique=True, nullable=False)
    description = db.Column(db.Text)


class CareerSkill(db.Model):
    __tablename__ = "career_skills"

    id = db.Column(db.Integer, primary_key=True)
    role_id = db.Column(db.Integer, db.ForeignKey("career_roles.role_id"), nullable=False)
    skill_id = db.Column(db.Integer, db.ForeignKey("skills.skill_id"), nullable=False)
    required_level = db.Column(db.Integer, nullable=False)
    weight = db.Column(db.Float, default=1.0)


class LearningProgress(db.Model):
    __tablename__ = "learning_progress"

    progress_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    skill_id = db.Column(db.Integer, db.ForeignKey("skills.skill_id"), nullable=False)
    status = db.Column(
        db.Enum("Not Started", "In Progress", "Completed"),
        default="Not Started"
    )
    completion_date = db.Column(db.Date)
=======

    __tablename__ = "users"

    user_id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    def get_id(self):
        return str(self.user_id)
>>>>>>> 68bf2f0 (Initial commit - SkillGraph AI)
