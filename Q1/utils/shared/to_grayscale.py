from PIL import Image


def to_grayscale(*, image: Image.Image) -> Image.Image:
	"""Reduce an image to one brightness channel (0 = black, 255 = white)."""
	return image.convert('L')
