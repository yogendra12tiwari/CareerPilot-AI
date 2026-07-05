import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer

from ml.preprocessing import clean_text


class FeatureEngineer:

    def __init__(self):

        self.vectorizer = TfidfVectorizer(
            stop_words="english",
            max_features=3000,
            ngram_range=(1,2)
        )

    def fit_transform(self, df):

        df["skills"] = df["skills"].apply(clean_text)

        X = self.vectorizer.fit_transform(df["skills"])

        return X

    def transform(self, text):

        return self.vectorizer.transform([clean_text(text)])