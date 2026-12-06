import matplotlib.pyplot as plt
from PIL import Image


def show_image_grid(
	*,
	rows: list[list[Image.Image]],
	titles: list[list[str]],
	row_labels: list[str] | None = None,
	title: str | None = None,
) -> None:
	"""Show a grid of images. titles has the same shape as rows; row_labels are written to the left of each row."""
	n_rows, n_cols = len(rows), len(rows[0])
	fig, axes = plt.subplots(n_rows, n_cols, figsize=(2.6 * n_cols, 2.9 * n_rows), squeeze=False, layout='constrained')
	for r, row in enumerate(rows):
		for c, image in enumerate(row):
			ax = axes[r, c]
			# A grayscale picture is one number per pixel, which matplotlib colors with its default colormap
			# (white comes out yellow). A gray colormap from 0 (black) to 255 (white) shows it as it is
			gray = {'cmap': 'gray', 'vmin': 0, 'vmax': 255} if image.mode == 'L' else {}
			ax.imshow(image, **gray)
			ax.set_title(titles[r][c], fontsize=9)
			# The frame stays on so the white padding is visible
			ax.set_xticks([])
			ax.set_yticks([])
		if row_labels:
			axes[r, 0].set_ylabel(row_labels[r], fontsize=10)
	if title:
		fig.suptitle(title)
	plt.show()
