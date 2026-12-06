import re
from itertools import groupby

import pandas as pd


def chunk_paragraphs(*, paragraphs: list[dict], tokenizer, max_tokens: int = 200, overlap_tokens: int = 40) -> pd.DataFrame:
	"""Split the paragraphs into chunks of whole sentences, of up to max_tokens tokens. One row per chunk.

	A chunk never crosses a section. It starts with the last sentences of the chunk before it, up to overlap_tokens,
	so that a fact next to a boundary keeps its context. A sentence longer than max_tokens is a chunk of its own.
	"""
	def n_tokens(text: str) -> int:
		return len(tokenizer.encode(text, add_special_tokens=False, verbose=False))

	rows = []
	for (article, section), group in groupby(paragraphs, key=lambda p: (p['article'], p['section'])):
		# Splits after . ! or ? followed by a space and a capital letter or a digit
		sentences = [s for p in group for s in re.split(r'(?<=[.!?])\s+(?=[A-Z0-9])', p['text'])]
		current, size = [], 0
		for sentence in sentences:
			length = n_tokens(sentence)
			if current and size + length > max_tokens:
				rows.append({'article': article, 'section': section, 'text': ' '.join(current)})
				# Keep the last sentences for the overlap, unless they leave no room for the next one
				while current and (size > overlap_tokens or size + length > max_tokens):
					size -= n_tokens(current.pop(0))
			current.append(sentence)
			size += length
		if current:
			rows.append({'article': article, 'section': section, 'text': ' '.join(current)})

	chunks = pd.DataFrame(rows)
	chunks['tokens'] = chunks['text'].map(n_tokens)
	return chunks.rename_axis('chunk')
