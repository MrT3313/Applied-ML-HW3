import torch


def generate_answers(*, conversations: list[list[dict]], model, tokenizer, max_new_tokens: int, batch_size: int) -> list[str]:
	"""The model's reply to each conversation, without sampling. Several are written at once, which is faster than generate_answer."""
	tokenizer.padding_side = 'left'  # the replies must start right after the prompts
	order = sorted(range(len(conversations)), key=lambda i: len(str(conversations[i])))
	replies = [''] * len(conversations)
	for start in range(0, len(order), batch_size):
		chosen = order[start:start + batch_size]
		inputs = tokenizer.apply_chat_template(
			[conversations[i] for i in chosen], add_generation_prompt=True, padding=True, return_dict=True, return_tensors='pt'
		).to(model.device)
		with torch.inference_mode():
			output = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False, temperature=None, top_p=None, top_k=None)
		texts = tokenizer.batch_decode(output[:, inputs['input_ids'].shape[1]:], skip_special_tokens=True)
		for i, text in zip(chosen, texts):
			replies[i] = text.strip()
	return replies
