IGNORED = -100  # the label PyTorch leaves out of the loss


def tokenize_example(*, messages: list[dict], reply: str, tokenizer) -> dict[str, list[int]]:
	"""Token ids of the messages and the reply, with labels on the reply only, so the loss does not count the prompt.

	The reply ends with the end of turn token, so the model also learns when to stop.
	"""
	prompt = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_dict=True)['input_ids']
	target = tokenizer(reply + tokenizer.eos_token, add_special_tokens=False)['input_ids']
	return {'input_ids': prompt + target, 'labels': [IGNORED] * len(prompt) + target}
