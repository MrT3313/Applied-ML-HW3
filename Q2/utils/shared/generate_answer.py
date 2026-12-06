import torch


def generate_answer(*, messages: list[dict], model, tokenizer, max_new_tokens: int = 120, tools: list[dict] | None = None) -> str:
	"""The chat model's reply to the messages. No sampling, so the same messages give the same reply.

	With tools, the prompt describes them, and the reply can be a call to one.
	"""
	inputs = tokenizer.apply_chat_template(messages, tools=tools, add_generation_prompt=True, return_dict=True, return_tensors='pt').to(model.device)
	with torch.inference_mode():
		output = model.generate(**inputs, max_new_tokens=max_new_tokens, do_sample=False, temperature=None, top_p=None, top_k=None)
	return tokenizer.decode(output[0, inputs['input_ids'].shape[1]:], skip_special_tokens=True).strip()
