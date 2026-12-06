import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.ticker import MaxNLocator

from Q1.utils.shared.plot_components_by_picture_count import CONDITION_STYLES


def plot_bic_aic_by_k(*, scores: dict[str, pd.DataFrame], title: str) -> None:
	"""Plot BIC and AIC against the number of clusters for each condition, marking the lowest of each.

	scores maps a condition's name to its BIC and AIC columns, indexed by k. Each panel has its own y axis, because
	the values depend on the number of pictures and components, so they cannot be compared between conditions.
	"""
	n_cols = 3
	n_rows = int(np.ceil((len(scores) + 1) / n_cols))  # + 1 leaves a free cell for the legend
	fig, axes = plt.subplots(n_rows, n_cols, figsize=(4.8 * n_cols, 3.6 * n_rows), squeeze=False, layout='constrained')
	for ax, (name, df) in zip(axes.flat, scores.items()):
		color, _ = CONDITION_STYLES[name.title()]
		best = df.idxmin()
		# AIC is the dashed line with hollow points
		for criterion, linestyle, face in (('BIC', '-', color), ('AIC', '--', 'white')):
			ax.plot(df.index, df[criterion], color=color, linestyle=linestyle, marker='o', markersize=6, markerfacecolor=face, linewidth=2)
			ax.plot(best[criterion], df.loc[best[criterion], criterion], 'o', color='black', markersize=13, markerfacecolor='none', markeredgewidth=1.5)
		ax.set_title(f'{name.title()}: lowest BIC at k = {best["BIC"]}, lowest AIC at k = {best["AIC"]}', fontsize=11)
		ax.set_xlabel('Number of clusters (k)')
		ax.xaxis.set_major_locator(MaxNLocator(integer=True))
		ax.grid(alpha=0.2)
	for ax in axes[:, 0]:
		ax.set_ylabel('Information criterion')

	# The free cells have no plot, and the first of them holds the legend
	free = axes.flat[len(scores):]
	for ax in free:
		ax.axis('off')
	free[0].legend(
		handles=[
			Line2D([], [], color='gray', marker='o', markersize=6, linewidth=2, label='BIC of each k'),
			Line2D([], [], color='gray', linestyle='--', marker='o', markersize=6, markerfacecolor='white', linewidth=2, label='AIC of each k'),
			Line2D([], [], color='black', linestyle='none', marker='o', markersize=13, markerfacecolor='none', markeredgewidth=1.5, label='Lowest value'),
		],
		loc='center',
		frameon=False,
		fontsize=12,
	)

	fig.suptitle(title, fontsize=15)
	plt.show()
