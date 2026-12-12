

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class CareerRole:
    name: str
    description: str
    required_skills: Dict[str, int]
    interests: List[str]
    experience_level: str


class AdvancedCareerRecommender:

    def __init__(self):

        self.roles = [

            CareerRole(
                name="Python Developer",
                description="Develops Python applications and backend systems.",
                required_skills={
                    "python": 90,
                    "sql": 70,
                    "flask": 70,
                    "django": 60,
                    "git": 60,
                    "rest api": 70
                },
                interests=["programming", "backend", "development"],
                experience_level="Beginner"
            ),

            CareerRole(
                name="Machine Learning Engineer",
                description="Builds and deploys machine learning models.",
                required_skills={
                    "python": 90,
                    "machine learning": 90,
                    "numpy": 70,
                    "pandas": 70,
                    "scikit-learn": 80,
                    "sql": 60
                },
                interests=["artificial intelligence", "machine learning", "research"],
                experience_level="Intermediate"
            ),

            CareerRole(
                name="Data Scientist",
                description="Analyzes data and builds predictive models.",
                required_skills={
                    "python": 85,
                    "sql": 80,
                    "pandas": 90,
                    "numpy": 80,
                    "machine learning": 75,
                    "power bi": 60
                },
                interests=["data analysis", "statistics", "research"],
                experience_level="Intermediate"
            ),

            CareerRole(
                name="Full Stack Developer",
                description="Develops both frontend and backend applications.",
                required_skills={
                    "html": 80,
                    "css": 80,
                    "javascript": 85,
                    "react": 75,
                    "node.js": 70,
                    "sql": 65,
                    "git": 60
                },
                interests=["web development", "frontend", "backend"],
                experience_level="Beginner"
            ),

            CareerRole(
                name="AI Engineer",
                description="Develops AI-powered applications and intelligent systems.",
                required_skills={
                    "python": 90,
                    "artificial intelligence": 85,
                    "machine learning": 85,
                    "deep learning": 75,
                    "natural language processing": 70,
                    "tensorflow": 65
                },
                interests=["artificial intelligence", "automation", "research"],
                experience_level="Intermediate"
            ),

            CareerRole(
                name="Backend Developer",
                description="Creates server-side applications and APIs.",
                required_skills={
                    "python": 80,
                    "java": 75,
                    "sql": 85,
                    "rest api": 80,
                    "django": 70,
                    "git": 60
                },
                interests=["backend", "programming", "development"],
                experience_level="Beginner"
            ),

            CareerRole(
                name="Frontend Developer",
                description="Builds responsive and interactive user interfaces.",
                required_skills={
                    "html": 90,
                    "css": 90,
                    "javascript": 90,
                    "react": 80,
                    "git": 60
                },
                interests=["frontend", "web development", "design"],
                experience_level="Beginner"
            )
        ]

    def normalize_skills(self, student_skills):

        normalized = {}

        for skill, level in student_skills.items():
            normalized[skill.lower().strip()] = max(
                0, min(100, float(level))
            )

        return normalized

    def calculate_skill_score(self, student_skills, required_skills):

        if not required_skills:
            return 0

        total_weight = sum(required_skills.values())
        earned_weight = 0

        matched = []
        missing = []

        for skill, required_level in required_skills.items():

            student_level = student_skills.get(skill, 0)

            contribution = min(
                student_level / required_level, 1
            ) * required_level

            earned_weight += contribution

            if student_level >= required_level:
                matched.append(skill)
            else:
                missing.append({
                    "skill": skill,
                    "current_level": round(student_level),
                    "required_level": required_level,
                    "gap": round(required_level - student_level)
                })

        score = (earned_weight / total_weight) * 100

        return round(score, 2), matched, missing

    def calculate_interest_score(self, student_interests, role_interests):

        if not student_interests:
            return 50

        student_interests = {
            item.lower().strip() for item in student_interests
        }

        role_interests = {
            item.lower().strip() for item in role_interests
        }

        matches = student_interests.intersection(role_interests)

        return round(
            len(matches) / len(role_interests) * 100, 2
        )

    def recommend(
        self,
        student_skills,
        student_interests=None,
        experience_level="Beginner",
        top_n=5
    ):

        if not student_skills:
            raise ValueError("Please provide student skills.")

        student_skills = self.normalize_skills(student_skills)
        student_interests = student_interests or []

        recommendations = []

        for role in self.roles:

            skill_result = self.calculate_skill_score(
                student_skills,
                role.required_skills
            )

            skill_score, matched, missing = skill_result

            interest_score = self.calculate_interest_score(
                student_interests,
                role.interests
            )

            # Weighted recommendation score
            final_score = (
                skill_score * 0.75 +
                interest_score * 0.25
            )

            recommendations.append({
                "career": role.name,
                "description": role.description,
                "match_percentage": round(final_score, 2),
                "skill_score": skill_score,
                "interest_score": interest_score,
                "matched_skills": matched,
                "missing_skills": missing,
                "experience_level": role.experience_level,
                "recommendations": [
                    f"Improve {item['skill']} from "
                    f"{item['current_level']} to "
                    f"{item['required_level']}"
                    for item in missing
                ]
            })

        recommendations.sort(
            key=lambda item: item["match_percentage"],
            reverse=True
        )

        return recommendations[:max(1, top_n)]


if __name__ == "__main__":

    student_skills = {
        "python": 85,
        "sql": 70,
        "flask": 75,
        "html": 90,
        "css": 85,
        "javascript": 80,
        "react": 65,
        "machine learning": 70,
        "numpy": 75,
        "pandas": 80,
        "git": 70
    }

    student_interests = [
        "artificial intelligence",
        "machine learning",
        "backend",
        "development"
    ]

    recommender = AdvancedCareerRecommender()

    results = recommender.recommend(
        student_skills=student_skills,
        student_interests=student_interests,
        experience_level="Beginner",
        top_n=5
    )

    print("\n========== SKILLGRAPH AI ==========")
    print("ADVANCED CAREER RECOMMENDATIONS")
    print("==================================")

    for index, result in enumerate(results, start=1):

        print(f"\n{index}. {result['career']}")
        print("Match:", result["match_percentage"], "%")
        print("Skill Score:", result["skill_score"], "%")
        print("Interest Score:", result["interest_score"], "%")
        print("Matched Skills:", result["matched_skills"])
        print("Missing Skills:")

        for skill in result["missing_skills"]:
            print(
                f"  - {skill['skill']}: "
                f"Current {skill['current_level']}, "
                f"Target {skill['required_level']}"
            )
