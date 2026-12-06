import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

from Q1.utils.shared.components_for_variance import VARIANCE_THRESHOLD

# One color and marker per condition, the same in every plot
CONDITION_STYLES = {
	'Blurred': ('#2a78d6', 'o'),
	'Features': ('#eb6834', 's'),
	'Geons': ('#1baf7a', '^'),
	'Realistic': ('#eda100', 'D'),
	'Silhouettes': ('#e87ba4', 'v'),
}

# Grayscale is dashed. With one condition it is also dark gray, as in plot_cumulative_variance
GRAY_COLOR = '#444444'


def plot_components_by_picture_count(
	*,
	results: dict[str, pd.DataFrame],
	gray_results: dict[str, pd.DataFrame] | None = None,
	threshold: float = VARIANCE_THRESHOLD,
) -> None:
	"""Plot the mean components needed against the number of pictures, with a min to max band, for each condition.

	results maps a condition's name (a key of CONDITION_STYLES) to its components_by_picture_count table.
	gray_results is the same for the grayscale pictures, drawn dashed on the same axes.
	"""
	single = len(results) == 1

	# One (results, line style, color override) per version of the pictures
	versions = [(results, '-', None)]
	if gray_results:
		versions.append((gray_results, '--', GRAY_COLOR if single else None))

	fig, ax = plt.subplots(figsize=(8, 5), layout='constrained')
	for data, linestyle, override in versions:
		for name, df in data.items():
			color, marker = CONDITION_STYLES[name]
			color = override or color
			ax.fill_between(df['pictures'], df['min'], df['max'], color=color, alpha=0.15, linewidth=0)
			ax.plot(df['pictures'], df['mean'], color=color, marker=marker, markersize=7, linewidth=2, linestyle=linestyle)
			# The last row is all the pictures, run once, so its marker is hollow
			full = df.iloc[-1]
			ax.plot(full['pictures'], full['mean'], color=color, marker=marker, markersize=7, markerfacecolor='white', markeredgewidth=2)

	ax.set_xlabel('Number of pictures')
	ax.set_ylabel(f'Components for {threshold:.0%} of the variance')
	ax.set_title(f'{", ".join(results) if single else "All conditions"}: components by number of pictures')
	ax.set_xlim(left=0)
	ax.set_ylim(bottom=0)
	ax.grid(alpha=0.2)

	# Which condition is which (several conditions only), and which line is RGB or grayscale
	handles = []
	if not single:
		handles += [Line2D([], [], color=c, marker=m, markersize=7, linewidth=2, label=n) for n, (c, m) in ((n, CONDITION_STYLES[n]) for n in results)]
	if gray_results:
		rgb_color = CONDITION_STYLES[next(iter(results))][0] if single else 'gray'
		gray_color = GRAY_COLOR if single else 'gray'
		handles += [
			Line2D([], [], color=rgb_color, linewidth=2, label='RGB'),
			Line2D([], [], color=gray_color, linewidth=2, linestyle='--', label='Grayscale'),
		]
	if handles:
		ax.legend(handles=handles, loc='upper left')

	# What the point, the band and the hollow point mean. One condition uses its own color and marker, several use gray
	color, marker = CONDITION_STYLES[next(iter(results))] if single else ('gray', 'o')
	n_samples = max(df['samples'].max() for df in results.values())
	fig.legend(
		handles=[
			Line2D([], [], color=color, marker=marker, markersize=7, linewidth=2, label=f'Mean of {n_samples} random samples'),
			Patch(facecolor=color, alpha=0.15, label=f'Lowest to highest of the {n_samples} samples'),
			Line2D([], [], color=color, marker=marker, markersize=7, markerfacecolor='white', markeredgewidth=2, linestyle='none', label='All pictures (one run)'),
		],
		loc='outside lower center',
		ncols=3,
		frameon=False,
		fontsize=9,
	)
	plt.show()
