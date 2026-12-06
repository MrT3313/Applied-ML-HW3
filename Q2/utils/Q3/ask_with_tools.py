from mcp import Client, MCPError

from Q2.utils.Q3.parse_tool_calls import parse_tool_calls
from Q2.utils.shared.generate_answer import generate_answer


def to_chat_tools(tools: list) -> list[dict]:
	"""The tools an MCP server lists, in the format of the chat template."""
	return [
		{'type': 'function', 'function': {'name': tool.name, 'description': tool.description, 'parameters': tool.input_schema}}
		for tool in tools
	]


async def call_tool(*, client: Client, name: str | None, arguments: dict) -> tuple[str, bool]:
	"""The text the server returns for a call, and whether it is an error."""
	if name is None:
		return 'Error: the tool call is not valid JSON with a name and arguments.', True
	try:
		result = await client.call_tool(name, arguments)
	except MCPError as error:  # such as a tool that does not exist
		return f'Error: {error}', True
	return '\n'.join(block.text for block in result.content), result.is_error


async def ask_with_tools(*, question: str, instructions: str, client: Client, model, tokenizer, max_rounds: int = 4) -> dict:
	"""The chat model's answer to a question, with the tools of an MCP server.

	The model cannot reach the server by itself. It writes a call as text, this client sends it to the server,
	and the result is put in the conversation. That repeats until the model answers without a call.
	Returns {'answer', 'calls'}, with one {'name', 'arguments', 'result', 'is_error'} for each call.
	"""
	tools = to_chat_tools((await client.list_tools()).tools)
	messages = [{'role': 'system', 'content': instructions}, {'role': 'user', 'content': question}]
	calls = []
	for _ in range(max_rounds):
		reply = generate_answer(messages=messages, model=model, tokenizer=tokenizer, tools=tools, max_new_tokens=250)
		requested = parse_tool_calls(reply)
		if not requested:
			return {'answer': reply, 'calls': calls}
		messages.append({'role': 'assistant', 'content': reply})
		for call in requested:
			result, is_error = await call_tool(client=client, **call)
			messages.append({'role': 'tool', 'content': result})
			calls.append({**call, 'result': result, 'is_error': is_error})
	return {'answer': '(no answer: too many rounds of calls)', 'calls': calls}
