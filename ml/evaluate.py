import joblib
import pandas as pd

from sklearn.metrics import (
    classification_report,
    confusion_matrix
)

from sklearn.model_selection import train_test_split

df = pd.read_csv("datasets/career_dataset.csv")

X = df["skills"]

y = df["role"]

vectorizer = joblib.load(
    "saved_models/vectorizer.pkl"
)

model = joblib.load(
    "saved_models/career_model.pkl"
)

X = vectorizer.transform(X)

_, X_test, _, y_test = train_test_split(

    X,

    y,

    test_size=0.2,

    random_state=42

)

predictions = model.predict(X_test)

print(classification_report(

    y_test,

    predictions

))

print(confusion_matrix(

    y_test,

    predictions

))