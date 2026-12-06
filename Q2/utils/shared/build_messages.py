import pandas as pd

UNKNOWN = "I don't know"
GUESS_INSTRUCTIONS = 'Answer the question in one or two sentences.'
INSTRUCTIONS = f'Answer the question in one or two sentences. If you do not know the answer, say exactly: {UNKNOWN}.'
CONTEXT_INSTRUCTIONS = (
	'Answer the question in one or two sentences, using only the sources given with it. '
	f'If the sources do not contain the answer, say exactly: {UNKNOWN}.'
)


def build_messages(*, question: str, retrieved: pd.DataFrame | None = None, allow_unknown: bool = True) -> list[dict]:
	"""Chat messages for a question. With retrieved chunks, they are put before the question as numbered sources.

	allow_unknown is only for questions without chunks: whether the model is told it can say it does not know.
	"""
	if retrieved is None:
		instructions = INSTRUCTIONS if allow_unknown else GUESS_INSTRUCTIONS
		return [{'role': 'system', 'content': instructions}, {'role': 'user', 'content': question}]

	sources = '\n\n'.join(f'[{i}] {row.article}, {row.section}\n{row.text}' for i, row in enumerate(retrieved.itertuples(), start=1))
	return [
		{'role': 'system', 'content': CONTEXT_INSTRUCTIONS},
		{'role': 'user', 'content': f'Sources:\n\n{sources}\n\nQuestion: {question}'},
	]
