import pandas as pd
import torch
from transformers import get_linear_schedule_with_warmup

from Q2.utils.Q2.mean_loss import mean_loss
from Q2.utils.Q2.pad_batch import pad_batch
from Q2.utils.Q2.tokenize_example import IGNORED


def train_model(
	*,
	model,
	train: list[dict],
	validation: list[dict],
	pad_id: int,
	epochs: int,
	batch_size: int,
	part_size: int,
	learning_rate: float,
	evaluate_every: int,
	seed: int,
) -> pd.DataFrame:
	"""Train the model's trainable weights with AdamW. The learning rate rises over the first 5% of steps, then falls to 0.

	Returns the validation loss, and the mean training loss of the steps since the row before, indexed by step.
	The order of the examples is random, with a fixed seed. Each batch goes through the model in parts of part_size
	examples, which needs less memory. The weights change once per batch, so the result is as if it went through at once.
	"""
	weights = [p for p in model.parameters() if p.requires_grad]
	optimizer = torch.optim.AdamW(weights, lr=learning_rate, weight_decay=0.01)
	steps_per_epoch = -(-len(train) // batch_size)  # rounded up
	n_steps = epochs * steps_per_epoch
	schedule = get_linear_schedule_with_warmup(optimizer, num_warmup_steps=n_steps // 20, num_training_steps=n_steps)
	generator = torch.Generator().manual_seed(seed)

	def n_labels(example: dict) -> int:
		return sum(label != IGNORED for label in example['labels'])

	def evaluate() -> float:
		return mean_loss(model=model, examples=validation, pad_id=pad_id, batch_size=part_size)

	history, recent, step = [{'step': 0, 'train': float('nan'), 'validation': evaluate()}], [], 0
	model.train()
	for _ in range(epochs):
		order = torch.randperm(len(train), generator=generator).tolist()
		for start in range(0, len(order), batch_size):
			# Examples of similar lengths in the same part need less padding
			batch = sorted((train[i] for i in order[start:start + batch_size]), key=lambda example: len(example['input_ids']))
			n_tokens, batch_loss = sum(n_labels(example) for example in batch), 0.0
			for part_start in range(0, len(batch), part_size):
				part = batch[part_start:part_start + part_size]
				share = sum(n_labels(example) for example in part) / n_tokens
				loss = model(**pad_batch(examples=part, pad_id=pad_id, device=model.device), use_cache=False).loss * share
				loss.backward()
				batch_loss += loss.item()
			torch.nn.utils.clip_grad_norm_(weights, 1.0)
			optimizer.step()
			schedule.step()
			optimizer.zero_grad()
			recent.append(batch_loss)
			step += 1
			if step % 10 == 0 and model.device.type == 'mps':
				torch.mps.empty_cache()  # on a Mac, freed memory is otherwise kept, and adds up as the lengths vary
			if step % evaluate_every == 0 or step == n_steps:
				history.append({'step': step, 'train': sum(recent) / len(recent), 'validation': evaluate()})
				recent = []
	model.eval()
	return pd.DataFrame(history).set_index('step')
