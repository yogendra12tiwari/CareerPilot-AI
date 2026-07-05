import joblib

model = joblib.load(
    "saved_models/career_model.pkl"
)

vectorizer = joblib.load(
    "saved_models/vectorizer.pkl"
)


def predict_role(text):

    features = vectorizer.transform([text])

    role = model.predict(features)[0]

    confidence = 0.95

    if hasattr(model, "predict_proba"):

        confidence = max(

            model.predict_proba(features)[0]

        )

    return role, confidence