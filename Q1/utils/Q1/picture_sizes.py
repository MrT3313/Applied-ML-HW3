import pandas as pd
from PIL import Image

from Q1.utils.shared.image_folder import ImageFolder


def picture_sizes(folder: ImageFolder) -> pd.DataFrame:
	"""One row per picture: file name, width, and height in pixels. Reads only the image headers."""
	rows = []
	for path in folder.files:
		with Image.open(path) as image:
			width, height = image.size
		rows.append({'picture': path.name, 'width': width, 'height': height})
	return pd.DataFrame(rows)
