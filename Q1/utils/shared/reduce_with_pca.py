import numpy as np
from sklearn.decomposition import PCA


def reduce_with_pca(*, X: np.ndarray, n_components: int | float = 2) -> tuple[np.ndarray, PCA]:
	"""Reduce X to n_components dimensions with PCA. Returns the reduced X (one row per picture) and the fitted PCA.

	An n_components between 0 and 1 is a share of the variance: PCA keeps the fewest components reaching it.
	"""
	pca = PCA(n_components=n_components)
	X_reduced = pca.fit_transform(X)

	return X_reduced, pca
