class Retriever:
    def __init__(self, embedder):
        self.embedder = embedder
    def retrieve(self, query, k=5):
        return self.embedder.search(query, k)
