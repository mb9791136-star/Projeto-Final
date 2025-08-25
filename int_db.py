import sqlite3

conn = sqlite3.connect(database.db)

c = conn.cursor()

c.execute('''
CREATE TABLE produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
)
''')

conn.commit()

conn.close()