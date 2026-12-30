"""Store the chunks in Chroma and search them by meaning, by words, or both."""
import hashlib

import chromadb
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer

from .chunks import ROOT


class Search:
    def __init__(self, chunks, folder=ROOT / "index"):
        self.chunks = {chunk["id"]: chunk for chunk in chunks}
        self.ids = list(self.chunks)
        texts = [chunk["text"] for chunk in chunks]

        # The name depends on the texts, so a changed handbook always gets a fresh collection.
        name = "handbook-" + hashlib.sha256("\n".join(self.ids + texts).encode()).hexdigest()[:16]
        client = chromadb.PersistentClient(path=str(folder))
        self.collection = client.get_or_create_collection(name, configuration={"hnsw": {"space": "cosine"}})
        if self.collection.count() < len(self.ids):
            pages = [{"page": chunk["page"], "heading": chunk["heading"]} for chunk in chunks]
            self.collection.upsert(ids=self.ids, documents=texts, metadatas=pages)

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.rows = self.vectorizer.fit_transform(texts)

    def by_meaning(self, question):
        """All ids, the closest meaning first."""
        return self.collection.query(query_texts=[question], n_results=len(self.ids))["ids"][0]

    def by_words(self, question):
        """All ids, the best match of words first."""
        scores = (self.rows @ self.vectorizer.transform([question]).T).toarray().ravel()
        return [self.ids[i] for i in np.argsort(-scores, kind="stable")]

    def by_both(self, question, k=60):
        """Join the two lists: each one gives a chunk 1 / (k + rank)."""
        scores = dict.fromkeys(self.ids, 0.0)
        for found in (self.by_words(question), self.by_meaning(question)):
            for rank, chunk_id in enumerate(found, 1):
                scores[chunk_id] += 1 / (k + rank)
        return sorted(scores, key=scores.get, reverse=True)

    def find(self, question, k=3, how="both"):
        """Return the best k chunks. how is 'words', 'meaning' or 'both'."""
        order = {"words": self.by_words, "meaning": self.by_meaning, "both": self.by_both}[how](question)
        return [self.chunks[chunk_id] for chunk_id in order[:k]]
