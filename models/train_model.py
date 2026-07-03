import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv("datasets/career_dataset.csv")

print(df.head())

# -----------------------------
# Features & Labels
# -----------------------------

X = df["skills"]
y = df["role"]

# -----------------------------
# TF-IDF Vectorizer
# -----------------------------

vectorizer = TfidfVectorizer()

X_vectorized = vectorizer.fit_transform(X)

# -----------------------------
# Train-Test Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# -----------------------------
# Train Model
# -----------------------------

model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

# -----------------------------
# Prediction
# -----------------------------

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("=" * 50)
print(f"Accuracy : {accuracy:.2f}")
print("=" * 50)

print(classification_report(y_test, predictions))

# -----------------------------
# Save Model
# -----------------------------

joblib.dump(model, "saved_models/career_model.pkl")
joblib.dump(vectorizer, "saved_models/vectorizer.pkl")

print("Model Saved Successfully!")