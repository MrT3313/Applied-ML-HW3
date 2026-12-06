import numpy as np
from sklearn.manifold import LocallyLinearEmbedding


def reduce_with_lle(*, X: np.ndarray, n_neighbors: int = 10, seed: int = 0) -> np.ndarray:
	"""Reduce X to 2 dimensions with LLE. Returns one row per picture.

	n_neighbors is how many neighbors each picture is written as a mix of. It must be below the number of pictures.
	"""
	lle = LocallyLinearEmbedding(n_components=2, n_neighbors=n_neighbors, random_state=seed)

	return lle.fit_transform(X)
