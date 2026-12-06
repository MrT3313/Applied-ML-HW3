import torch

from Q2.utils.Q2.tokenize_example import IGNORED


def pad_batch(*, examples: list[dict], pad_id: int, device) -> dict[str, torch.Tensor]:
	"""The examples as tensors of one length, filled on the right with padding the model does not read."""
	longest = max(len(example['input_ids']) for example in examples)
	batch = {'input_ids': [], 'labels': [], 'attention_mask': []}
	for example in examples:
		n_pad = longest - len(example['input_ids'])
		batch['input_ids'].append(example['input_ids'] + [pad_id] * n_pad)
		batch['labels'].append(example['labels'] + [IGNORED] * n_pad)
		batch['attention_mask'].append([1] * len(example['input_ids']) + [0] * n_pad)
	return {name: torch.tensor(rows, device=device) for name, rows in batch.items()}
