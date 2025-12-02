from celery import Celery
import sqlite3
import os
from datetime import datetime
import random

REDIS = "redis://localhost:6379/0"
celery_app = Celery('worker', broker=REDIS, backend=REDIS)

def is_probable_prime(n: int) -> bool:
    if n < 2:
        return False
    small = [2,3,5,7,11,13,17,19,23,29]
    for p in small:
        if n % p == 0:
            return n == p
    d = n - 1
    s = 0
    while d % 2 == 0:
        d//=2
        s+=1
    bases = [2,3,5,7,11]
    def check(a):
        x = pow(a, d, n)
        if x == 1 or x == n-1:
            return True
        for _ in range(s-1):
            x = (x*x)%n
            if x == n-1:
                return True
        return False
    return all(check(a) for a in bases)

def random_candidate(digits):
    start = 10**(digits-1)
    end = 10**digits - 1
    n = random.randint(start, end)
    if n % 2 == 0:
        n += 1
    return n

@celery_app.task(name="worker.tasks.generate_primes")
def generate_primes(request_id, quantity, digits):
    conn = sqlite3.connect("primos.db")
    c = conn.cursor()
    found = 0
    seen = set()

    while found < quantity:
        cand = random_candidate(digits)
        if cand in seen:
            continue
        seen.add(cand)

        if is_probable_prime(cand):
            c.execute('INSERT INTO primes (request_id, prime, created_at) VALUES (?,?,?)',
                      (request_id, str(cand), datetime.utcnow().isoformat()))
            conn.commit()
            found += 1
    conn.close()
    return {"request_id": request_id, "generated": found}
