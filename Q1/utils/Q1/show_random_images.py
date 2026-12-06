import random

from PIL import Image

from Q1.utils.shared.show_image_grid import show_image_grid


def show_random_images(*, images: list[Image.Image] | dict[str, list[Image.Image]], names: list[str], k: int = 5, seed: int = 0) -> None:
	"""Show k random images in a row, titled with their names. The same sample every run (fixed seed), without repeats.

	images can also map a label to one version of the same pictures (ex {'RGB': ..., 'Grayscale': ...}). Then the same
	k pictures are shown in every version, one labeled row per version.
	"""
	versions = images if isinstance(images, dict) else {'': images}
	# One sample for every version, so each column is the same picture
	sample = random.Random(seed).sample(range(len(names)), k=k)

	show_image_grid(
		rows=[[version[i] for i in sample] for version in versions.values()],
		titles=[[names[i] for i in sample] for _ in versions],
		row_labels=list(versions) if isinstance(images, dict) else None,
	)
