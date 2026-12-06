import numpy as np
from sklearn.decomposition import PCA

from Q1.utils.shared.components_for_variance import VARIANCE_THRESHOLD


def confirm_components(*, X: np.ndarray, d: int, threshold: float = VARIANCE_THRESHOLD) -> None:
	"""Let PCA choose the number of components for threshold, and print whether it matches d and the reduced shape."""
	pca = PCA(n_components=threshold)
	X_reduced = pca.fit_transform(X)
	print('From the cumulative variance:', d, 'components')
	print(f'PCA(n_components={threshold}):', pca.n_components_, 'components')
	print('Match:', d == pca.n_components_)
	print('Reduced shape:', X_reduced.shape)
