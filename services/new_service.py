from fastapi import FastAPI
from pydantic import BaseModel
import uuid
import sqlite3
from datetime import datetime
from celery import Celery
import os

app = FastAPI()

REDIS = "redis://localhost:6379/0"
celery = Celery('tasks', broker=REDIS, backend=REDIS)

class NewRequest(BaseModel):
    quantity: int
    digits: int

@app.post('/new')
def create_request(req: NewRequest):
    req_id = 'req_' + uuid.uuid4().hex[:8]

    conn = sqlite3.connect('primos.db')
    c = conn.cursor()
    c.execute('INSERT INTO requests (id,total_required,digits,created_at) VALUES (?,?,?,?)',
              (req_id, req.quantity, req.digits, datetime.utcnow().isoformat()))
    conn.commit()
    conn.close()

    celery.send_task('worker.tasks.generate_primes', args=[req_id, req.quantity, req.digits])

    return {'request_id': req_id}
