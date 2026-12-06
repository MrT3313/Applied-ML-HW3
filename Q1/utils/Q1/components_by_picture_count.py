import numpy as np
import pandas as pd

from Q1.utils.shared.components_for_variance import VARIANCE_THRESHOLD, components_for_variance


def components_by_picture_count(
	*,
	X: np.ndarray,
	step: int = 10,
	n_samples: int = 20,
	seed: int = 0,
	threshold: float = VARIANCE_THRESHOLD,
) -> pd.DataFrame:
	"""Repeat components_for_variance on random samples of the pictures (rows of X), for a growing number of pictures.

	Returns one row per sample size (step, 2 * step, ... and all the pictures) with the mean, min and max number of
	components over n_samples samples. Pictures are never repeated within a sample.
	"""
	rng = np.random.default_rng(seed)  # fixed seed, so the result is the same every run
	sizes = sorted({*range(step, len(X) + 1, step), len(X)})

	results = []
	for size in sizes:
		# There is only one way to pick every picture, so the full set is run once
		repeats = 1 if size == len(X) else n_samples
		counts = []
		for _ in range(repeats):
			rows = rng.choice(len(X), size=size, replace=False)
			_, d = components_for_variance(X=X[rows], threshold=threshold)
			counts.append(d)
		results.append({'pictures': size, 'samples': repeats, 'mean': np.mean(counts), 'min': min(counts), 'max': max(counts)})

	return pd.DataFrame(results).round({'mean': 1})
