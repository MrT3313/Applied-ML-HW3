import numpy as np
import pandas as pd
from sklearn.mixture import GaussianMixture


def em_by_k(
	*,
	X: np.ndarray,
	k_max: int,
	covariance_type: str,
	reg_covar: float,
	n_init: int = 100,
	seed: int = 0,
) -> tuple[pd.DataFrame, dict[int, GaussianMixture]]:
	"""Fit a Gaussian mixture with EM for every k from 1 to k_max. Returns the BIC and AIC of each k, and each k's fitted model.

	covariance_type is the shape the clusters can take ('full', 'tied', 'diag' or 'spherical').
	reg_covar is added to every variance, so that a cluster of few pictures cannot shrink to a point.
	n_init is how many random starts each k gets (the one with the highest likelihood is kept).
	"""
	models = {}
	for k in range(1, k_max + 1):
		models[k] = GaussianMixture(
			n_components=k,
			covariance_type=covariance_type,
			reg_covar=reg_covar,
			n_init=n_init,
			random_state=seed,
		).fit(X)
	scores = {k: {'BIC': model.bic(X), 'AIC': model.aic(X)} for k, model in models.items()}

	return pd.DataFrame.from_dict(scores, orient='index').rename_axis('k'), models
