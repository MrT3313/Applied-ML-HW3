import numpy as np
from PIL import Image


def flatten_images(*, images: list[Image.Image]) -> np.ndarray:
	"""Stack images into a matrix: one row per picture, one column per pixel and color channel."""
	return np.stack([np.asarray(image).ravel() for image in images])
