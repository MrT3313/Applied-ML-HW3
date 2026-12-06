import torch

from Q2.utils.Q2.pad_batch import pad_batch
from Q2.utils.Q2.tokenize_example import IGNORED


def mean_loss(*, model, examples: list[dict], pad_id: int, batch_size: int) -> float:
	"""Cross-entropy of the replies, averaged over all their tokens. Dropout is off, and the model's mode is put back after."""
	was_training = model.training
	model.eval()
	examples = sorted(examples, key=lambda example: len(example['input_ids']))  # similar lengths need less padding
	total, n_tokens = 0.0, 0
	with torch.inference_mode():
		for start in range(0, len(examples), batch_size):
			batch = pad_batch(examples=examples[start:start + batch_size], pad_id=pad_id, device=model.device)
			n = (batch['labels'][:, 1:] != IGNORED).sum().item()
			total += model(**batch, use_cache=False).loss.item() * n
			n_tokens += n
	model.train(was_training)
	return total / n_tokens
