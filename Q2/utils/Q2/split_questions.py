import pandas as pd


def normalize_questions(questions: pd.Series) -> pd.Series:
	"""Lowercase letters only, with slots such as {{Order Number}} blanked, so questions that differ only in a number match."""
	blanked = questions.str.lower().str.replace(r'\{\{[^}]*\}\}', ' ', regex=True).str.replace(r'[^a-z ]', '', regex=True)
	return blanked.str.split().str.join(' ')


def split_questions(*, data: pd.DataFrame, unseen_categories: list[str], counts: dict[str, int], unseen_count: int, seed: int) -> dict[str, pd.DataFrame]:
	"""Random rows per intent: counts rows for each named split, and unseen_count of each intent of the unseen categories.

	Only one row of each normalized question is kept, so no question is in two splits. The unseen categories are in
	none of the named splits, only in 'unseen'.
	"""
	rows = data.sample(frac=1, random_state=seed)
	rows = rows[~normalize_questions(rows['instruction']).duplicated()]
	is_unseen = rows['category'].isin(unseen_categories)

	order = rows.groupby('intent').cumcount()  # the place of each row within its intent, in the shuffled order
	splits, start = {}, 0
	for name, count in counts.items():
		splits[name] = rows[~is_unseen & order.between(start, start + count - 1)]
		start += count
	splits['unseen'] = rows[is_unseen & (order < unseen_count)]
	return splits
