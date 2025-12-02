from fastapi import FastAPI
import sqlite3

app = FastAPI()

@app.get('/status/{request_id}')
def get_status(request_id: str):
    conn = sqlite3.connect('primos.db')
    c = conn.cursor()
    c.execute('SELECT COUNT(*) FROM primes WHERE request_id=?', (request_id,))
    count = c.fetchone()[0]
    c.execute('SELECT total_required FROM requests WHERE id=?', (request_id,))
    r = c.fetchone()
    conn.close()

    if not r:
        return {'error': 'request not found'}

    total = r[0]
    return {'request_id': request_id, 'generated': count, 'total_required': total}
