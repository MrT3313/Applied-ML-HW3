import urllib.parse

from Q2.utils.Q3.fetch_json import fetch_json

DICTIONARY_URL = 'https://api.dictionaryapi.dev/api/v2/entries/en/'


def dictionary_entry(*, word: str, max_definitions: int = 3, max_words: int = 10) -> dict | None:
	"""Meanings of an English word from the Free Dictionary API, or None if it has no entry.

	Each part of speech has definitions, examples, synonyms and antonyms. They are cut short, to keep the prompt small.
	"""
	entries = fetch_json(url=DICTIONARY_URL + urllib.parse.quote(word.strip().lower(), safe=''))
	if entries is None:
		return None

	meanings = {}
	for meaning in (meaning for entry in entries for meaning in entry['meanings']):
		found = meanings.setdefault(meaning['partOfSpeech'], {'definitions': [], 'examples': [], 'synonyms': [], 'antonyms': []})
		for definition in meaning['definitions']:
			found['definitions'].append(definition['definition'])
			if definition.get('example'):
				found['examples'].append(definition['example'])
		# The API lists some words for the part of speech, and some for a single definition
		for source in (meaning, *meaning['definitions']):
			for kind in ('synonyms', 'antonyms'):
				found[kind] += [other for other in source[kind] if other not in found[kind]]

	limits = {'definitions': max_definitions, 'examples': max_definitions, 'synonyms': max_words, 'antonyms': max_words}
	return {
		'word': entries[0]['word'],
		'meanings': [
			{'part_of_speech': part, **{kind: found[kind][:limit] for kind, limit in limits.items() if found[kind]}}
			for part, found in meanings.items()
		],
	}
