from sentence_transformers import SentenceTransformer
import numpy as np

# Load model once (important for performance)
_model = SentenceTransformer("all-MiniLM-L6-v2")


def embed_chunks(chunks: list) -> np.ndarray:
    """
    Converts text chunks into dense vector embeddings.

    Args:
        chunks: List of text chunks

    Returns:
        NumPy array of embeddings
    """

    if not chunks:
        return np.array([])

    embeddings = _model.encode(
        chunks,
        show_progress_bar=False,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings