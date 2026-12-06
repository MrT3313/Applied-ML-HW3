from PIL import Image

# Pixels per side, shared by all five conditions so their component counts are comparable
IMAGE_SIZE = 128


def resize_square(*, image: Image.Image, size: int = IMAGE_SIZE) -> Image.Image:
	"""Resize an image to size x size pixels. An image that is not already square is stretched."""
	return image.resize((size, size), Image.Resampling.LANCZOS)
