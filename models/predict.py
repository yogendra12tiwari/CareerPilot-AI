import joblib

# Load model only once
model = joblib.load("saved_models/career_model.pkl")
vectorizer = joblib.load("saved_models/vectorizer.pkl")


def predict_role(skills_text):

    vector = vectorizer.transform([skills_text])

    prediction = model.predict(vector)[0]

    probability = model.predict_proba(vector).max()

    return prediction, probability