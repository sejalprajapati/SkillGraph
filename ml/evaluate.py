
import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "saved_models",
    "career_classifier.pkl"
)


def predict_career(student_skills):

    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            "Model not found. Run python -m ml.train_model first."
        )

    saved = joblib.load(MODEL_PATH)

    model = saved["model"]
    features = saved["features"]

    missing = set(features) - set(student_skills)

    if missing:
        raise ValueError(
            f"Missing student features: {sorted(missing)}"
        )

    input_data = pd.DataFrame(
        [[student_skills[feature] for feature in features]],
        columns=features
    )

    probabilities = model.predict_proba(input_data)[0]

    results = sorted(
        zip(model.classes_, probabilities),
        key=lambda item: item[1],
        reverse=True
    )

    return [
        {
            "career": career,
            "probability": round(float(score) * 100, 2)
        }
        for career, score in results
    ]


if __name__ == "__main__":

    student = {
        "python": 85,
        "java": 40,
        "sql": 75,
        "html": 50,
        "css": 45,
        "javascript": 60,
        "react": 35,
        "machine_learning": 80,
        "pandas": 85,
        "numpy": 80,
        "interest_ai": 95,
        "interest_data": 75,
        "interest_web": 30,
        "interest_backend": 50
    }

    predictions = predict_career(student)

    print("\n===== AI CAREER PREDICTIONS =====")

    for result in predictions:
        print(
            result["career"],
            ":", result["probability"], "%"
        )
