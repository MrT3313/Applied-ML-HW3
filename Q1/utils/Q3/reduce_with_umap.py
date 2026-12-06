import warnings

import numpy as np

# umap loads tqdm.auto, which warns when ipywidgets is missing; no progress bar is used here
with warnings.catch_warnings():
	warnings.filterwarnings('ignore', message='IProgress not found')
	from umap import UMAP


def reduce_with_umap(*, X: np.ndarray, n_neighbors: int = 10, seed: int = 0) -> np.ndarray:
	"""Reduce X to 2 dimensions with UMAP. Returns one row per picture.

	n_neighbors is how many neighbors each picture is kept close to. It must be below the number of pictures.
	"""
	# A fixed seed already limits UMAP to one job, and saying so avoids a warning
	umap = UMAP(n_components=2, n_neighbors=n_neighbors, random_state=seed, n_jobs=1)

	return umap.fit_transform(X)
