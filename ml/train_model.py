import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import accuracy_score

# -----------------------------
# Load Dataset
# -----------------------------

df = pd.read_csv("datasets/career_dataset.csv")

X = df["skills"]
y = df["role"]

# -----------------------------
# TF-IDF
# -----------------------------

vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(X)

# -----------------------------
# Split
# -----------------------------

X_train, X_test, y_train, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42

)

# -----------------------------
# Models
# -----------------------------

models = {

    "Logistic Regression":
        LogisticRegression(max_iter=1000),

    "Linear SVM":
        LinearSVC(),

    "Naive Bayes":
        MultinomialNB()

}

best_model = None

best_accuracy = 0

best_name = ""

# -----------------------------
# Training
# -----------------------------

for name, model in models.items():

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(

        y_test,

        predictions

    )

    print(f"{name}: {accuracy:.4f}")

    if accuracy > best_accuracy:

        best_accuracy = accuracy

        best_model = model

        best_name = name

# -----------------------------
# Save
# -----------------------------

joblib.dump(

    best_model,

    "saved_models/career_model.pkl"

)

joblib.dump(

    vectorizer,

    "saved_models/vectorizer.pkl"

)

print()

print("Best Model:", best_name)

print("Accuracy:", best_accuracy)