from PIL import Image

# Every picture in DATA has a white background. A color name works in any image mode, unlike 255 (red in RGB)
WHITE = 'white'


def pad_to_square(*, image: Image.Image, fill: str = WHITE) -> Image.Image:
	"""Center an image on a square canvas as wide as its longer side, keeping its proportions and color mode."""
	side = max(image.size)
	canvas = Image.new(image.mode, (side, side), fill)
	canvas.paste(image, ((side - image.width) // 2, (side - image.height) // 2))

	return canvas
