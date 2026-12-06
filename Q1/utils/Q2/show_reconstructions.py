from PIL import Image

from Q1.utils.shared.show_image_grid import show_image_grid


def show_reconstructions(
	*,
	originals: list[Image.Image],
	reconstructions: list[Image.Image],
	names: list[str],
	n_components: int,
	title: str,
	per_row: int = 5,
) -> None:
	"""Show each original with its reconstruction right below it, per_row pictures at a time."""
	rows, titles, row_labels = [], [], []
	for start in range(0, len(originals), per_row):
		chunk = slice(start, start + per_row)
		rows += [originals[chunk], reconstructions[chunk]]
		titles += [names[chunk], [f'{n_components} components'] * len(names[chunk])]
		row_labels += ['Original', 'Reconstruction']

	show_image_grid(rows=rows, titles=titles, row_labels=row_labels, title=title)
