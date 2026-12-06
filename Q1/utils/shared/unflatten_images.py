import numpy as np
from PIL import Image

from Q1.utils.shared.resize_square import IMAGE_SIZE


def unflatten_images(*, X: np.ndarray, size: int = IMAGE_SIZE) -> list[Image.Image]:
	"""The reverse of flatten_images for square RGB pictures: one picture per row of X."""
	# A reconstruction can fall slightly outside 0 to 255, which a picture cannot store
	pixels = np.clip(np.rint(X), 0, 255).astype(np.uint8)

	return [Image.fromarray(row.reshape(size, size, 3)) for row in pixels]
