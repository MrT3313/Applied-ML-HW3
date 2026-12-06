import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score


def kmeans_by_k(*, X: np.ndarray, k_max: int, n_init: int = 200, seed: int = 0) -> tuple[pd.Series, dict[int, np.ndarray]]:
	"""Run K-Means for every k from 2 to k_max. Returns the silhouette score of each k, and each k's cluster labels.

	n_init is how many random starts each k gets (the one with the lowest inertia is kept).
	"""
	labels = {}
	for k in range(2, k_max + 1):
		labels[k] = KMeans(n_clusters=k, n_init=n_init, random_state=seed).fit_predict(X)
	scores = {k: silhouette_score(X, k_labels) for k, k_labels in labels.items()}

	return pd.Series(scores, name='silhouette').rename_axis('k'), labels
