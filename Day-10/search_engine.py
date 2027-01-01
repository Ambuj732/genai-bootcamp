import math
from typing import Optional

from embedding_engine import EmbeddingEngine


class SearchEngine:
    """
    Assignment 2 & 5 (Bonus): Local semantic search engine using cosine similarity.

    Methods:
        - similarity()
        - top_k()
        - search()
    """

    def __init__(
        self,
        embedding_engine: EmbeddingEngine,
        documents: Optional[list[str]] = None,
        embeddings=None,
    ):
        self.engine = embedding_engine
        self.documents: list[str] = list(documents) if documents is not None else list(embedding_engine.documents)
        self.embeddings = embeddings if embeddings is not None else embedding_engine.embeddings

    def index(self, documents: list[str]) -> None:
        """Creates and stores embeddings for the given list of documents."""
        self.documents = list(documents)
        self.embeddings = self.engine.create_embeddings(self.documents, fit_vocabulary=True)

    def similarity(self, vec_a, vec_b) -> float:
        """
        Computes cosine similarity between two embedding vectors.
        Uses scikit-learn when installed, otherwise falls back to pure-Python math.
        """
        try:
            import numpy as np
            from sklearn.metrics.pairwise import cosine_similarity

            a = np.asarray(vec_a, dtype=float).reshape(1, -1)
            b = np.asarray(vec_b, dtype=float).reshape(1, -1)
            return float(cosine_similarity(a, b)[0][0])
        except ImportError:
            dot = sum(float(x) * float(y) for x, y in zip(vec_a, vec_b))
            norm_a = math.sqrt(sum(float(x) * float(x) for x in vec_a))
            norm_b = math.sqrt(sum(float(y) * float(y) for y in vec_b))
            if norm_a == 0.0 or norm_b == 0.0:
                return 0.0
            return dot / (norm_a * norm_b)

    def top_k(self, query: str, k: int = 3) -> list[tuple[float, str]]:
        """
        Returns the top-k most semantically similar documents as (score, document) pairs,
        sorted from highest to lowest cosine similarity.
        """
        if not self.documents or self.embeddings is None:
            raise ValueError("No documents indexed. Load documents before searching.")
        if not query or not query.strip():
            return []

        query_vec = self.engine.encode_query(query.strip())
        scored = [
            (self.similarity(query_vec, doc_vec), doc)
            for doc_vec, doc in zip(self.embeddings, self.documents)
        ]
        scored.sort(key=lambda item: item[0], reverse=True)
        return scored[: max(1, k)]

    def search(self, query: str) -> Optional[tuple[float, str]]:
        """Returns the single best matching (score, document) pair for a query."""
        results = self.top_k(query, k=1)
        return results[0] if results else None
