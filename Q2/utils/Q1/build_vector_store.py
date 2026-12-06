import sqlite3

import numpy as np
import pandas as pd
import sqlite_vec


def build_vector_store(*, chunks: pd.DataFrame, embeddings: np.ndarray, path: str = ':memory:') -> sqlite3.Connection:
	"""SQLite database with the chunks in one table and their embeddings in a sqlite-vec table, matched by rowid.

	Any tables already in the database are replaced. The default keeps the database in memory.
	"""
	db = sqlite3.connect(path)
	db.enable_load_extension(True)
	sqlite_vec.load(db)
	db.enable_load_extension(False)

	with db:
		db.execute('DROP TABLE IF EXISTS chunks')
		db.execute('DROP TABLE IF EXISTS chunk_vectors')
		db.execute('CREATE TABLE chunks(id INTEGER PRIMARY KEY, article TEXT, section TEXT, text TEXT)')
		db.execute(f'CREATE VIRTUAL TABLE chunk_vectors USING vec0(embedding float[{embeddings.shape[1]}] distance_metric=cosine)')
		for i, (row, embedding) in enumerate(zip(chunks.itertuples(), embeddings)):
			db.execute('INSERT INTO chunks VALUES (?, ?, ?, ?)', (i, row.article, row.section, row.text))
			db.execute('INSERT INTO chunk_vectors(rowid, embedding) VALUES (?, ?)', (i, sqlite_vec.serialize_float32(embedding.tolist())))

	return db
