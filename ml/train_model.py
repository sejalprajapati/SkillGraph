
import os
import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


# Project directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATASET_DIR = os.path.join(BASE_DIR, "datasets")
MODEL_DIR = os.path.join(BASE_DIR, "ml", "saved_models")

os.makedirs(DATASET_DIR, exist_ok=True)
os.makedirs(MODEL_DIR, exist_ok=True)


# Features used by the models
FEATURES = [
    "python",
    "java",
    "sql",
    "html",
    "css",
    "javascript",
    "react",
    "machine_learning",
    "pandas",
    "numpy",
    "interest_ai",
    "interest_data",
    "interest_web",
    "interest_backend"
]


# Career skill profiles used to create prototype training data
CAREER_PROFILES = {
    "Python Developer": [
        90, 55, 75, 40, 40, 55, 30, 45, 50, 50, 40, 40, 30, 90
    ],
    "Machine Learning Engineer": [
        95, 40, 65, 20, 20, 35, 20, 95, 85, 90, 100, 75, 20, 50
    ],
    "Data Scientist": [
        90, 35, 85, 15, 15, 30, 10, 80, 95, 90, 80, 100, 15, 35
    ],
    "Full Stack Developer": [
        50, 45, 65, 95, 95, 95, 90, 20, 20, 20, 20, 20, 100, 75
    ],
    "AI Engineer": [
        95, 45, 50, 20, 20, 35, 25, 95, 70, 85, 100, 65, 20, 45
    ],
    "Backend Developer": [
        80, 85, 90, 25, 25, 50, 20, 30, 30, 30, 25, 35, 20, 100
    ],
    "Frontend Developer": [
        35, 25, 35, 100, 95, 100, 90, 10, 10, 10, 10, 15, 100, 20
    ]
}


def generate_training_dataset(samples_per_career=150):

    rng = np.random.default_rng(42)
    rows = []

    for career, profile in CAREER_PROFILES.items():

        for _ in range(samples_per_career):

            values = np.array(profile, dtype=float)

            # Introduce variation between synthetic students
            noise = rng.normal(0, 12, len(FEATURES))
            values = np.clip(values + noise, 0, 100)

            row = dict(zip(FEATURES, values))
            row["career"] = career

            rows.append(row)

    dataset = pd.DataFrame(rows)

    dataset = dataset.sample(
        frac=1,
        random_state=42
    ).reset_index(drop=True)

    return dataset


def train_models():

    print("\nGenerating prototype training dataset...")

    dataset = generate_training_dataset()

    dataset_path = os.path.join(
        DATASET_DIR,
        "student_career_data.csv"
    )

    dataset.to_csv(dataset_path, index=False)

    print("Dataset saved:", dataset_path)
    print("Dataset shape:", dataset.shape)

    X = dataset[FEATURES]
    y = dataset["career"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    # Random Forest career prediction model
    print("\nTraining Random Forest Classifier...")

    classifier = Pipeline([
        ("scaler", StandardScaler()),
        ("model", RandomForestClassifier(
            n_estimators=200,
            max_depth=12,
            min_samples_split=4,
            random_state=42,
            class_weight="balanced"
        ))
    ])

    classifier.fit(X_train, y_train)

    predictions = classifier.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    print("\n========== MODEL EVALUATION ==========")
    print("Accuracy:", round(accuracy * 100, 2), "%")

    print("\nClassification Report:")
    print(classification_report(
        y_test,
        predictions,
        zero_division=0
    ))

    print("\nConfusion Matrix:")
    print(confusion_matrix(
        y_test,
        predictions,
        labels=classifier.classes_
    ))

    # Save classifier
    classifier_path = os.path.join(
        MODEL_DIR,
        "career_classifier.pkl"
    )

    joblib.dump({
        "model": classifier,
        "features": FEATURES,
        "classes": list(classifier.classes_)
    }, classifier_path)

    print("\nCareer model saved:", classifier_path)

    # K-Means student clustering model
    print("\nTraining K-Means Clustering...")

    cluster_model = Pipeline([
        ("scaler", StandardScaler()),
        ("model", KMeans(
            n_clusters=5,
            random_state=42,
            n_init=10
        ))
    ])

    cluster_labels = cluster_model.fit_predict(X)

    dataset["skill_cluster"] = cluster_labels

    cluster_path = os.path.join(
        MODEL_DIR,
        "student_cluster_model.pkl"
    )

    joblib.dump({
        "model": cluster_model,
        "features": FEATURES
    }, cluster_path)

    print("Cluster model saved:", cluster_path)

    print("\nCluster distribution:")
    print(dataset["skill_cluster"].value_counts().sort_index())

    print("\n========== TRAINING COMPLETED ==========")


if __name__ == "__main__":
    train_models()
