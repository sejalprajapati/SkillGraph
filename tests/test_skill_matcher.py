
import pytest

from models.skill_matcher import calculate_skill_match


def test_perfect_skill_match():

    student = {
        "Python": 80,
        "SQL": 70
    }

    requirements = {
        "Python": {"level": 80, "weight": 3},
        "SQL": {"level": 70, "weight": 2}
    }

    result = calculate_skill_match(student, requirements)

    assert result["match_percentage"] == 100
    assert result["missing_skills"] == []


def test_missing_skills():

    student = {
        "Python": 50
    }

    requirements = {
        "Python": {"level": 80, "weight": 3},
        "SQL": {"level": 70, "weight": 2}
    }

    result = calculate_skill_match(student, requirements)

    assert result["match_percentage"] < 100
    assert len(result["missing_skills"]) == 2


def test_empty_student_skills():

    student = {}

    requirements = {
        "Python": {"level": 80, "weight": 3}
    }

    result = calculate_skill_match(student, requirements)

    assert result["match_percentage"] == 0


def test_case_insensitive_matching():

    student = {
        "python": 80
    }

    requirements = {
        "Python": {"level": 80, "weight": 3}
    }

    result = calculate_skill_match(student, requirements)

    assert result["match_percentage"] == 100
