import numpy as np

# Every picture shows one of these, and its file name starts with the object's name
OBJECTS = ('airplane', 'car', 'chair', 'cup', 'dog', 'donkey', 'duck', 'hat')


def pick_different_objects(*, names: list[str], k: int, rng: np.random.Generator) -> list[int]:
	"""Pick k random objects, then one random picture of each. Returns the positions of the pictures in names.

	A file name that does not start with an object (ex: 'page 8-3.jpg' in geons) is never picked.
	"""
	by_object = {obj: [i for i, name in enumerate(names) if name.lower().startswith(obj)] for obj in OBJECTS}
	chosen = rng.choice([obj for obj in OBJECTS if by_object[obj]], size=k, replace=False)

	return [int(rng.choice(by_object[obj])) for obj in chosen]
