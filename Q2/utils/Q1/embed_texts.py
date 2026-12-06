import numpy as np
from sentence_transformers import SentenceTransformer


def embed_texts(*, texts: list[str], embedder: SentenceTransformer) -> np.ndarray:
	"""Embedding of each text, scaled to length 1: one row of float32 values per text."""
	return embedder.encode(texts, normalize_embeddings=True, show_progress_bar=False).astype(np.float32)
