import matplotlib.pyplot as plt
import numpy as np

from Q1.utils.shared.pick_different_objects import OBJECTS

# One color per object, the same in every plot (the Okabe-Ito colors, chosen for color blindness)
OBJECT_COLORS = dict(zip(OBJECTS, ('#000000', '#E69F00', '#56B4E9', '#009E73', '#F0E442', '#0072B2', '#D55E00', '#CC79A7')))


def plot_objects_2d(
	*,
	points: dict[str, np.ndarray],
	objects: dict[str, list[str]],
	axis_labels: dict[str, tuple[str, str]],
	title: str,
) -> None:
	"""Scatter plot of each condition's pictures in 2 dimensions, one dot per picture, colored by object.

	points, objects and axis_labels all map a condition's name to its values. points holds one row per picture.
	"""
	n_cols = 3
	n_rows = int(np.ceil((len(points) + 1) / n_cols))  # + 1 leaves a free cell for the legend
	fig, axes = plt.subplots(n_rows, n_cols, figsize=(4.8 * n_cols, 4.4 * n_rows), layout='constrained')
	for ax, (name, X_2d) in zip(axes.flat, points.items()):
		for obj, color in OBJECT_COLORS.items():
			rows = [i for i, picture_object in enumerate(objects[name]) if picture_object == obj]
			ax.scatter(X_2d[rows, 0], X_2d[rows, 1], s=65, color=color, edgecolor='#333333', linewidth=0.6, label=obj.title(), zorder=2)
		ax.set_title(f'{name.title()} ({len(X_2d)} pictures)')
		ax.set_xlabel(axis_labels[name][0])
		ax.set_ylabel(axis_labels[name][1])
		ax.grid(alpha=0.2)

	# The free cells have no plot, and the first of them holds the legend
	free = axes.flat[len(points):]
	for ax in free:
		ax.axis('off')
	handles, labels = axes.flat[0].get_legend_handles_labels()
	free[0].legend(handles, labels, title='Object in the picture', loc='center', frameon=False, fontsize=12, title_fontsize=12)

	fig.suptitle(title, fontsize=15)
	plt.show()
