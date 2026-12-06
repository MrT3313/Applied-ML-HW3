import numpy as np
from sklearn.decomposition import PCA

# Share of the variance to preserve
VARIANCE_THRESHOLD = 0.95


def components_for_variance(*, X: np.ndarray, threshold: float = VARIANCE_THRESHOLD) -> tuple[np.ndarray, int]:
	"""Fit PCA with every component. Returns the cumulative explained variance and the fewest components reaching threshold."""
	pca = PCA()
	pca.fit(X)
	cumsum = np.cumsum(pca.explained_variance_ratio_)
	d = int(np.argmax(cumsum >= threshold)) + 1  # argmax finds the first True; +1 because positions start at 0

	return cumsum, d
