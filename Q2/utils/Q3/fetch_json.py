import json
import urllib.error
import urllib.request


def fetch_json(*, url: str):
	"""The JSON at the URL, or None if the API has nothing there (404).

	The client name is generic: no key, email or other detail of the user is sent.
	"""
	request = urllib.request.Request(url, headers={'User-Agent': 'python-mcp-notebook/1.0'})
	try:
		with urllib.request.urlopen(request, timeout=30) as response:
			return json.load(response)
	except urllib.error.HTTPError as error:
		if error.code == 404:
			return None
		raise
