
import re
from collections import defaultdict

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class AdvancedSkillMatcher:

    SKILL_ALIASES = {
        "python": ["python", "python programming"],
        "java": ["java", "core java"],
        "c++": ["c++", "cpp"],
        "javascript": ["javascript", "js"],
        "react": ["react", "react.js", "reactjs"],
        "node.js": ["node.js", "nodejs"],
        "flask": ["flask"],
        "django": ["django"],
        "machine learning": ["machine learning", "ml"],
        "deep learning": ["deep learning", "dl"],
        "artificial intelligence": ["artificial intelligence", "ai"],
        "natural language processing": ["natural language processing", "nlp"],
        "data science": ["data science"],
        "sql": ["sql", "mysql", "postgresql"],
        "mongodb": ["mongodb", "mongo db"],
        "html": ["html", "html5"],
        "css": ["css", "css3"],
        "git": ["git", "github"],
        "aws": ["aws", "amazon web services"],
        "docker": ["docker"],
        "pandas": ["pandas"],
        "numpy": ["numpy"],
        "scikit-learn": ["scikit-learn", "sklearn"],
        "tensorflow": ["tensorflow"],
        "pytorch": ["pytorch"],
        "power bi": ["power bi", "powerbi"],
        "excel": ["excel", "microsoft excel"],
        "data structures": ["data structures", "dsa"],
        "rest api": ["rest api", "restful api"],
    }

    def normalize(self, text):
        return re.sub(r"\s+", " ", text.lower()).strip()

    def extract_skills(self, text):
        text = self.normalize(text)
        found_skills = []

        for skill, aliases in self.SKILL_ALIASES.items():
            for alias in aliases:
                pattern = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"

                if re.search(pattern, text):
                    found_skills.append(skill)
                    break

        return sorted(set(found_skills))

    def semantic_similarity(self, resume_text, job_text):
        try:
            vectorizer = TfidfVectorizer(
                stop_words="english",
                ngram_range=(1, 2),
                max_features=5000
            )

            vectors = vectorizer.fit_transform(
                [resume_text, job_text]
            )

            score = cosine_similarity(
                vectors[0:1], vectors[1:2]
            )[0][0]

            return round(float(score) * 100, 2)

        except ValueError:
            return 0.0

    def calculate_skill_score(self, resume_skills, job_skills):
        if not job_skills:
            return 0.0

        matched = set(resume_skills) & set(job_skills)

        return round(
            (len(matched) / len(set(job_skills))) * 100,
            2
        )

    def analyze(self, resume_text, job_description):

        if not resume_text.strip():
            raise ValueError("Resume text cannot be empty.")

        if not job_description.strip():
            raise ValueError("Job description cannot be empty.")

        resume_skills = self.extract_skills(resume_text)
        job_skills = self.extract_skills(job_description)

        matched_skills = sorted(
            set(resume_skills) & set(job_skills)
        )

        missing_skills = sorted(
            set(job_skills) - set(resume_skills)
        )

        extra_skills = sorted(
            set(resume_skills) - set(job_skills)
        )

        skill_score = self.calculate_skill_score(
            resume_skills, job_skills
        )

        semantic_score = self.semantic_similarity(
            resume_text, job_description
        )

        # Weighted final score
        final_score = (
            skill_score * 0.65 +
            semantic_score * 0.35
        )

        if final_score >= 80:
            category = "Excellent Match"
        elif final_score >= 65:
            category = "Good Match"
        elif final_score >= 45:
            category = "Moderate Match"
        else:
            category = "Low Match"

        return {
            "final_score": round(final_score, 2),
            "skill_score": skill_score,
            "semantic_score": semantic_score,
            "category": category,
            "resume_skills": resume_skills,
            "required_skills": job_skills,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "additional_skills": extra_skills,
            "recommendations": [
                f"Learn {skill}" for skill in missing_skills
            ]
        }


if __name__ == "__main__":

    resume = """
    B.Tech Computer Science student.
    Skilled in Python, Java, Flask, MySQL,
    HTML, CSS, JavaScript, Machine Learning,
    Pandas, NumPy and Git.
    Developed a resume matching project.
    """

    job = """
    We are hiring a Python Developer.
    Required skills: Python, Flask, Django,
    MySQL, REST API, Machine Learning,
    Docker, Git and JavaScript.
    """

    matcher = AdvancedSkillMatcher()
    result = matcher.analyze(resume, job)

    print("\n===== SKILLGRAPH AI ANALYSIS =====")
    print("Final Match:", result["final_score"], "%")
    print("Category:", result["category"])
    print("Skill Score:", result["skill_score"], "%")
    print("Semantic Score:", result["semantic_score"], "%")
    print("Matched Skills:", result["matched_skills"])
    print("Missing Skills:", result["missing_skills"])
    print("Extra Skills:", result["additional_skills"])
    print("Recommendations:", result["recommendations"])
