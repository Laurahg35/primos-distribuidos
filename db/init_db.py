import sqlite3

conn = sqlite3.connect('primos.db')
c = conn.cursor()

c.execute('''
CREATE TABLE IF NOT EXISTS requests (
    id TEXT PRIMARY KEY,
    total_required INTEGER,
    digits INTEGER,
    created_at TEXT
)
''')

c.execute('''
CREATE TABLE IF NOT EXISTS primes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    request_id TEXT,
    prime TEXT,
    created_at TEXT
)
''')

conn.commit()
conn.close()
print('DB initialized')
