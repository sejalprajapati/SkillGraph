
import numpy as np

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


SKILL_COLUMNS = [
    "Python",
    "Java",
    "C++",
    "JavaScript",
    "React",
    "Machine Learning",
    "SQL",
    "Data Science"
]


def cluster_students(student_data, clusters=3):

    if len(student_data) < clusters:
        raise ValueError(
            "Number of students must be at least equal to clusters."
        )

    X = np.array([
        [
            student.get(skill, 0)
            for skill in SKILL_COLUMNS
        ]
        for student in student_data
    ], dtype=float)

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    model = KMeans(
        n_clusters=clusters,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    return {
        "labels": labels.tolist(),
        "centers": scaler.inverse_transform(
            model.cluster_centers_
        ).tolist(),
        "model": model
    }


if __name__ == "__main__":

    students = [
        {"Python": 90, "Java": 20, "C++": 30, "JavaScript": 20,
         "React": 10, "Machine Learning": 90, "SQL": 70, "Data Science": 90},

        {"Python": 85, "Java": 15, "C++": 20, "JavaScript": 15,
         "React": 10, "Machine Learning": 85, "SQL": 80, "Data Science": 85},

        {"Python": 20, "Java": 90, "C++": 80, "JavaScript": 20,
         "React": 10, "Machine Learning": 20, "SQL": 50, "Data Science": 20},

        {"Python": 20, "Java": 30, "C++": 20, "JavaScript": 90,
         "React": 85, "Machine Learning": 20, "SQL": 60, "Data Science": 20},

        {"Python": 25, "Java": 25, "C++": 30, "JavaScript": 85,
         "React": 90, "Machine Learning": 15, "SQL": 55, "Data Science": 15}
    ]

    result = cluster_students(students, clusters=3)

    print("Student Cluster Labels:")
    print(result["labels"])

    print("Cluster Centers:")
    print(result["centers"])
