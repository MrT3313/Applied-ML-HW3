import json
import re

TOOL_CALL = re.compile(r'<tool_call>\s*(.*?)\s*(?:</tool_call>|$)', re.DOTALL)


def parse_tool_calls(reply: str) -> list[dict]:
	"""Tool calls in a Qwen reply: a list of {'name', 'arguments'}. A call that cannot be read has the name None."""
	calls = []
	for text in TOOL_CALL.findall(reply):
		try:
			call = json.loads(text)
			calls.append({'name': call['name'], 'arguments': dict(call.get('arguments') or {})})
		except (ValueError, KeyError, TypeError, AttributeError):
			calls.append({'name': None, 'arguments': {}})
	return calls
