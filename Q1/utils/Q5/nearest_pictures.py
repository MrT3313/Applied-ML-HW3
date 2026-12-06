import numpy as np


def nearest_pictures(*, X_new: np.ndarray, X: np.ndarray) -> np.ndarray:
	"""For each row of X_new, the index of the closest row of X (Euclidean distance).

	With both in the same PCA space, this is also the distance between their pictures after inverse_transform(),
	because PCA's projection back to the pictures keeps distances.
	"""
	distances = ((X_new[:, None, :] - X[None, :, :]) ** 2).sum(axis=2)

	return distances.argmin(axis=1)
