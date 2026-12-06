import json
import urllib.parse
import urllib.request
from pathlib import Path

from bs4 import BeautifulSoup

API_URL = 'https://en.wikipedia.org/w/api.php'
SKIPPED_SECTIONS = {'See also', 'Notes', 'References', 'External links', 'Further reading', 'Bibliography'}


def download_article(*, title: str, revision: int, folder: Path) -> list[dict]:
	"""Paragraphs of one revision of a Wikipedia article: a list of {'article', 'section', 'text'}.

	The revision is fixed, so the text is the same on every run. It is saved in folder, and only downloaded once.
	"""
	# A colon is not allowed in file names on Windows
	path = folder / f'{title.replace(":", "").replace(" ", "_")}_{revision}.json'
	if path.exists():
		return json.loads(path.read_text(encoding='utf-8'))

	query = urllib.parse.urlencode({'action': 'parse', 'oldid': revision, 'prop': 'text', 'format': 'json', 'formatversion': 2})
	request = urllib.request.Request(f'{API_URL}?{query}', headers={'User-Agent': 'python-rag-notebook/1.0'})
	with urllib.request.urlopen(request, timeout=60) as response:
		page = json.load(response)['parse']
	if page['title'] != title:
		raise ValueError(f'revision {revision} is of {page["title"]!r}, not {title!r}')

	soup = BeautifulSoup(page['text'], 'html.parser')
	# Citation marks, styles, tables, captions and the table of contents are not prose
	for tag in soup.select('sup.reference, style, table, figure, .toc, .navbox, .hatnote, .mw-editsection, .reflist'):
		tag.decompose()

	paragraphs, section = [], 'Introduction'
	for tag in soup.find_all(['h2', 'h3', 'p', 'li']):
		text = ' '.join(tag.get_text().split())
		if tag.name in ('h2', 'h3'):
			section = text if tag.name == 'h2' or section not in SKIPPED_SECTIONS else section
		elif text and section not in SKIPPED_SECTIONS and not tag.find_parent('li'):
			paragraphs.append({'article': title, 'section': section, 'text': text})

	folder.mkdir(parents=True, exist_ok=True)
	path.write_text(json.dumps(paragraphs, ensure_ascii=False, indent=1), encoding='utf-8')
	return paragraphs
