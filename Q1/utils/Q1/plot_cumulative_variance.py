import matplotlib.pyplot as plt
import numpy as np

from Q1.utils.shared.components_for_variance import VARIANCE_THRESHOLD

RGB_COLOR = '#2a78d6'
GRAY_COLOR = '#444444'


def plot_cumulative_variance(
	*,
	cumsum: np.ndarray,
	d: int,
	title: str,
	gray_cumsum: np.ndarray | None = None,
	gray_d: int | None = None,
	threshold: float = VARIANCE_THRESHOLD,
) -> None:
	"""Plot cumulative explained variance against the number of components, marking threshold and d.

	gray_cumsum and gray_d add the grayscale version of the same pictures as a second curve.
	"""
	# One (label, cumsum, d, color) per curve
	curves = [('RGB' if gray_cumsum is not None else 'Cumulative explained variance', cumsum, d, RGB_COLOR)]
	if gray_cumsum is not None:
		curves.append(('Grayscale', gray_cumsum, gray_d, GRAY_COLOR))

	fig, ax = plt.subplots(figsize=(8, 5), layout='constrained')
	handles, notes = [], []
	for label, c, n, color in curves:
		curve, = ax.plot(range(1, len(c) + 1), c, color=color, linewidth=2, label=label)
		# Vertical line and point at the fewest components reaching the threshold
		ax.axvline(n, color=color, linestyle=':', linewidth=1)
		ax.plot(n, c[n - 1], 'o', color=color, markersize=8)
		handles.append(curve)
		notes.append(f'{label + ": " if len(curves) > 1 else ""}{n} components, {c[n - 1]:.1%}')
	threshold_line = ax.axhline(threshold, color='gray', linestyle='--', linewidth=1, label=f'{threshold:.0%} threshold')

	# The label goes on the roomier side of the dotted lines, so it never runs past the edge
	most = max(n for _, _, n, _ in curves)
	if most > len(cumsum) / 2:
		ax.text(min(n for _, _, n, _ in curves) - 1, 0.05, '\n'.join(notes), ha='right')
	else:
		ax.text(most + 1, 0.05, '\n'.join(notes), ha='left')

	ax.set_xlabel('Number of components')
	ax.set_ylabel('Cumulative explained variance')
	ax.set_title(f'{title}: components needed for {threshold:.0%} of the variance')
	ax.set_ylim(0, 1.05)
	ax.grid(alpha=0.2)

	# The points and dotted lines need no entry: they share their curve's color, and the text names their counts
	fig.legend(
		handles=[*handles, threshold_line],
		loc='outside lower center',
		ncols=len(handles) + 1,
		frameon=False,
		fontsize=9,
	)
	plt.show()
