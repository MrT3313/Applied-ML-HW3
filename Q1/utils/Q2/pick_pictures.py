import numpy as np

from Q1.utils.shared.pick_different_objects import OBJECTS


def pick_pictures(*, names: list[str], k: int, rng: np.random.Generator) -> list[int]:
	"""Pick k random pictures that cover as many objects as possible. Returns their positions in names.

	The objects are taken in a random order, one random picture each, and the order starts over once
	every object has one, so 10 pictures show all 8 objects and 2 of them twice.
	A file name that does not start with an object (ex: 'page 8-3.jpg' in geons) is never picked.
	"""
	by_object = [[i for i, name in enumerate(names) if name.lower().startswith(obj)] for obj in OBJECTS]
	# Each object's pictures in a random order, and the objects themselves in a random order
	queues = [list(rng.permutation(positions)) for positions in by_object if positions]
	queues = [queues[i] for i in rng.permutation(len(queues))]

	picks = []
	while len(picks) < k:
		for queue in queues:
			if queue and len(picks) < k:
				picks.append(int(queue.pop()))

	return picks
