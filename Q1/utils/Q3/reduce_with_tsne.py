import numpy as np
from sklearn.manifold import TSNE


def reduce_with_tsne(*, X: np.ndarray, perplexity: float = 10, seed: int = 0) -> np.ndarray:
	"""Reduce X to 2 dimensions with t-SNE, starting from PCA. Returns one row per picture.

	perplexity is roughly how many neighbors each picture is kept close to. It must be below the number of pictures.
	"""
	tsne = TSNE(n_components=2, perplexity=perplexity, init='pca', learning_rate='auto', random_state=seed)

	return tsne.fit_transform(X)
