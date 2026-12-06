import re
from collections import Counter

import pandas as pd

SLOT = re.compile(r'\{\{([^}]*)\}\}')


def find_slots(text: str) -> set[str]:
	"""Names of the slots in the text, ignoring capitals: {{Order Number}} is 'order number'."""
	return {' '.join(name.split()).casefold() for name in SLOT.findall(text)}


def word_f1(*, text: str, reference: str) -> float:
	"""Overlap of the words of two texts, from 0 to 1. Repeats count, and the order does not."""
	a, b = (Counter(re.findall(r'[a-z0-9]+', t.casefold())) for t in (text, reference))
	shared = (a & b).total()
	return 2 * shared / (a.total() + b.total()) if shared else 0.0


def score_replies(*, replies: pd.Series, references: pd.Series, questions: pd.Series, known_slots: set[str]) -> pd.DataFrame:
	"""One row of scores per reply.

	added_slot: whether it has a slot that was not in the question.
	matched_slot: whether added_slot is the same as for the reference reply.
	unknown_slots: how many of its added slots are not in known_slots.
	numbered_steps: whether it has a line that starts with a number and a dot.
	words: its length. word_f1: the overlap of its words with the reference reply.
	"""
	rows = []
	for reply, reference, question in zip(replies, references, questions):
		added = find_slots(reply) - find_slots(question)
		rows.append({
			'added_slot': bool(added),
			'matched_slot': bool(added) == bool(find_slots(reference) - find_slots(question)),
			'unknown_slots': len(added - known_slots),
			'numbered_steps': bool(re.search(r'^\s*\d+\.', reply, flags=re.MULTILINE)),
			'words': len(reply.split()),
			'word_f1': word_f1(text=reply, reference=reference),
		})
	return pd.DataFrame(rows, index=replies.index)
