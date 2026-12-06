import sqlite3

import pandas as pd
import sqlite_vec
from sentence_transformers import SentenceTransformer

from Q2.utils.Q1.embed_texts import embed_texts


def retrieve_chunks(*, question: str, db: sqlite3.Connection, embedder: SentenceTransformer, k: int = 4) -> pd.DataFrame:
	"""The k chunks closest to the question by cosine distance, closest first."""
	embedding = embed_texts(texts=[question], embedder=embedder)[0]
	rows = db.execute(
		'''
		SELECT chunks.id, distance, article, section, text
		FROM (SELECT rowid, distance FROM chunk_vectors WHERE embedding MATCH ? AND k = ?) AS nearest
		JOIN chunks ON chunks.id = nearest.rowid
		ORDER BY distance
		''',
		(sqlite_vec.serialize_float32(embedding.tolist()), k),
	).fetchall()

	return pd.DataFrame(rows, columns=['chunk', 'distance', 'article', 'section', 'text'])
