import faiss
import numpy as np


class FAISSVectorStore:
    """
    Simple FAISS-based vector store for lease document chunks.
    """

    def __init__(self, dimension: int):
        self.dimension = dimension
        self.index = faiss.IndexFlatIP(dimension)  # cosine similarity
        self.text_chunks = []

    def add(self, embeddings: np.ndarray, chunks: list):
        """
        Add embeddings and corresponding text chunks to the index.
        """

        if embeddings.size == 0:
            return

        if embeddings.shape[1] != self.dimension:
            raise ValueError("Embedding dimension mismatch")

        self.index.add(embeddings)
        self.text_chunks.extend(chunks)

    def search(self, query_embedding: np.ndarray, top_k: int = 3) -> list:
        """
        Retrieve top-k most similar chunks for a query embedding.
        """

        if self.index.ntotal == 0:
            return []

        scores, indices = self.index.search(query_embedding, top_k)

        results = []
        for idx in indices[0]:
            if idx < len(self.text_chunks):
                results.append(self.text_chunks[idx])

        return results