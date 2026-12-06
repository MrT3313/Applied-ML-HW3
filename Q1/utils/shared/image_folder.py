from pathlib import Path

from PIL import Image

IMAGE_SUFFIXES = {'.jpg', '.jpeg', '.png'}


class ImageFolder:
	"""A handle for one condition's folder. Select pictures by position, slice, or file name; files open only when selected."""

	def __init__(self, path):
		self.path = Path(path)
		# Skips hidden files such as .DS_Store. Case-insensitive sort keeps each object's pictures together.
		self.files = sorted(
			(p for p in self.path.iterdir() if p.suffix.lower() in IMAGE_SUFFIXES and not p.name.startswith('.')),
			key=lambda p: (p.name.lower(), p.name),
		)
		if not self.files:
			raise FileNotFoundError(f'No images found in {self.path.resolve()}')

	@property
	def names(self):
		return [p.name for p in self.files]

	def find(self, text):
		"""File names containing text, ignoring case."""
		return [name for name in self.names if text.lower() in name.lower()]

	def __len__(self):
		return len(self.files)

	def __getitem__(self, key):
		if isinstance(key, slice):
			return [self._open(p) for p in self.files[key]]
		if isinstance(key, str):
			if key not in self.names:
				raise KeyError(f'{key!r} is not in {self.path.name}')
			return self._open(self.files[self.names.index(key)])
		return self._open(self.files[key])

	def __repr__(self):
		return f'ImageFolder({self.path.name!r}, {len(self)} images)'

	@staticmethod
	def _open(path):
		with Image.open(path) as image:
			return image.convert('RGB')
