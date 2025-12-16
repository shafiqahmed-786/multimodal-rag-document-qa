from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

class Embedder:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.vectors = None
        self.metadata = []

    def build_index(self, chunks):
        texts = [c["content"] for c in chunks]
        self.vectors = self.vectorizer.fit_transform(texts)
        self.metadata = chunks

    def search(self, query, k=5):
        query_vec = self.vectorizer.transform([query])
        scores = (self.vectors @ query_vec.T).toarray().ravel()
        top_indices = scores.argsort()[-k:][::-1]
        return [self.metadata[i] for i in top_indices]
