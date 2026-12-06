from Q1.utils.shared.pick_different_objects import OBJECTS

# Two file names do not start with their object, so these were labeled by looking at the pictures
MISNAMED = {
	'ChariThreeQuarters_V4.jpg': 'chair',  # features, a misspelled chair
	'page 8-3.jpg': 'donkey',  # geons, built like the other donkeys
}


def picture_objects(*, names: list[str]) -> list[str]:
	"""The object (one of OBJECTS) in each picture, read from the start of its file name or from MISNAMED."""
	return [MISNAMED.get(name) or next(obj for obj in OBJECTS if name.lower().startswith(obj)) for name in names]
