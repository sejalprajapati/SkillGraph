
import re

SKILL_DATABASE = {
    "Python": ["python"],
    "Java": ["java", "core java"],
    "C++": ["c++", "cpp"],
    "JavaScript": ["javascript", "js"],
    "React": ["react", "react.js"],
    "Flask": ["flask"],
    "Django": ["django"],
    "MySQL": ["mysql"],
    "MongoDB": ["mongodb"],
    "Machine Learning": ["machine learning", "ml"],
    "Deep Learning": ["deep learning"],
    "NLP": ["natural language processing", "nlp"],
    "Pandas": ["pandas"],
    "NumPy": ["numpy"],
    "Scikit-learn": ["scikit-learn", "sklearn"],
    "HTML": ["html"],
    "CSS": ["css"],
    "Node.js": ["node.js", "nodejs"],
    "AWS": ["amazon web services", "aws"],
    "Docker": ["docker"],
    "Git": ["git"],
    "GitHub": ["github"]
}


def extract_skills(text):

    text = text.lower()
    text = re.sub(r"\s+", " ", text)

    found_skills = []

    for skill, keywords in SKILL_DATABASE.items():

        for keyword in keywords:

            pattern = r"(?<!\w)" + re.escape(keyword) + r"(?!\w)"

            if re.search(pattern, text):
                found_skills.append(skill)
                break

    return sorted(set(found_skills))


if __name__ == "__main__":

    sample = """
    Developed projects using Python, Flask,
    MySQL, Machine Learning and React.
    """

    print(extract_skills(sample))
