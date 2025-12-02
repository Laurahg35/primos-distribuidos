from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get('/result/{request_id}')
def get_result(request_id: str):
    conn = sqlite3.connect('primos.db')
    c = conn.cursor()
    c.execute('SELECT prime FROM primes WHERE request_id=? ORDER BY id', (request_id,))
    rows = c.fetchall()
    conn.close()

    return {'request_id': request_id, 'primes': [r[0] for r in rows]}
