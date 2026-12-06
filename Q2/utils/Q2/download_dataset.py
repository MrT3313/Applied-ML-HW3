import io
import urllib.request
import zipfile
from pathlib import Path

API_URL = 'https://www.kaggle.com/api/v1/datasets/download'


def download_dataset(*, name: str, version: int, file: str, folder: Path) -> Path:
	"""Path of one file of one version of a public Kaggle dataset. No Kaggle account is needed.

	The version is fixed, so the data is the same on every run. It is saved in folder, and only downloaded once.
	"""
	path = folder / file
	if path.exists():
		return path

	request = urllib.request.Request(f'{API_URL}/{name}?datasetVersionNumber={version}', headers={'User-Agent': 'python-fine-tuning-notebook/1.0'})
	with urllib.request.urlopen(request, timeout=120) as response:
		archive = zipfile.ZipFile(io.BytesIO(response.read()))
	folder.mkdir(parents=True, exist_ok=True)
	path.write_bytes(archive.read(file))
	return path
