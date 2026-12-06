import numpy as np
from sklearn.decomposition import PCA

from Q1.utils.shared.components_for_variance import VARIANCE_THRESHOLD


def reconstruct_from_pca(*, X: np.ndarray, threshold: float = VARIANCE_THRESHOLD) -> tuple[np.ndarray, PCA]:
	"""Reduce X with the fewest components reaching threshold, then project it back to the original space.

	Returns the reconstructed X (same shape as X) and the fitted PCA.
	"""
	pca = PCA(n_components=threshold)
	X_reduced = pca.fit_transform(X)
	X_recovered = pca.inverse_transform(X_reduced)

	return X_recovered, pca
