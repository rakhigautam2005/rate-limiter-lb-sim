import time
import asyncio
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

CAPACITY = 5
REFILL_RATE = 1
MAX_WAIT = 5

def _refill(client_id):
    bucket_key = f"tb:{client_id}:tokens"
    ts_key = f"tb:{client_id}:ts"

    now = time.time()
    last_ts = r.get(ts_key)
    tokens = r.get(bucket_key)

    if last_ts is None or tokens is None:
        tokens = CAPACITY
        last_ts = now
    else:
        last_ts = float(last_ts)
        tokens = float(tokens)
        elapsed = now - last_ts
        tokens = min(CAPACITY, tokens + elapsed * REFILL_RATE)

    r.set(bucket_key, tokens)
    r.set(ts_key, now)
    return tokens

async def allow_request(client_id):
    start = time.time()

    while time.time() - start < MAX_WAIT:
        tokens = _refill(client_id)

        if tokens >= 1:
            r.set(f"tb:{client_id}:tokens", tokens - 1)
            return True

        await asyncio.sleep(0.2)

    return False
