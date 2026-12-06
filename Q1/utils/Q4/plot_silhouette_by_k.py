import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

from Q1.utils.shared.plot_components_by_picture_count import CONDITION_STYLES


def plot_silhouette_by_k(*, scores: dict[str, pd.Series], title: str) -> None:
	"""Plot the silhouette score against the number of clusters for each condition, marking the best k.

	scores maps a condition's name to its scores, indexed by k. The panels share the y axis, so conditions can be compared.
	"""
	n_cols = 3
	n_rows = int(np.ceil((len(scores) + 1) / n_cols))  # + 1 leaves a free cell for the legend
	fig, axes = plt.subplots(n_rows, n_cols, figsize=(4.8 * n_cols, 3.6 * n_rows), sharey=True, layout='constrained')
	for ax, (name, condition_scores) in zip(axes.flat, scores.items()):
		color, marker = CONDITION_STYLES[name.title()]
		best_k = condition_scores.idxmax()
		ax.plot(condition_scores.index, condition_scores, color=color, marker=marker, markersize=6, linewidth=2)
		ax.axvline(best_k, color='gray', linestyle=':', linewidth=1.5, zorder=0)
		ax.set_title(f'{name.title()}: k = {best_k} (score {condition_scores[best_k]:.3f})')
		ax.set_xlabel('Number of clusters (k)')
		ax.xaxis.set_major_locator(MaxNLocator(integer=True))
		ax.tick_params(labelleft=True)
		ax.grid(alpha=0.2)
	for ax in axes[:, 0]:
		ax.set_ylabel('Silhouette score')
	axes.flat[0].set_ylim(bottom=0)

	# The free cells have no plot, and the first of them holds the legend
	free = axes.flat[len(scores):]
	for ax in free:
		ax.axis('off')
	free[0].legend(
		handles=[
			Line2D([], [], color='gray', marker='o', markersize=6, linewidth=2, label='Silhouette score of each k'),
			Line2D([], [], color='gray', linestyle=':', linewidth=1.5, label='Chosen k (highest score)'),
		],
		loc='center',
		frameon=False,
		fontsize=12,
	)

	fig.suptitle(title, fontsize=15)
	plt.show()
