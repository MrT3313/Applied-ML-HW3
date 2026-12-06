from collections import Counter

import numpy as np
import pandas as pd


def cluster_contents(*, labels: np.ndarray, objects: list[str]) -> pd.DataFrame:
	"""One row per cluster, largest first: how many pictures it holds, and how many of each object."""
	rows = []
	for cluster in np.unique(labels):
		counts = Counter(obj for label, obj in zip(labels, objects) if label == cluster)
		rows.append({
			'pictures': sum(counts.values()),
			'objects': ', '.join(f'{count} {obj}' for obj, count in counts.most_common()),
		})
	df = pd.DataFrame(rows).sort_values(['pictures', 'objects'], ascending=[False, True], ignore_index=True)
	df.index = pd.RangeIndex(1, len(df) + 1, name='cluster')

	return df
