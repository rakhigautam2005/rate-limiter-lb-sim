import time
import redis

r = redis.Redis(host="redis", port=6379, decode_responses=True)

LIMIT = 5
WINDOW = 10

def allow_request(client_id: str) -> bool:
    key = f"rate:{client_id}:{int(time.time()) // WINDOW}"
    count = r.incr(key)
    if count == 1:
        r.expire(key, WINDOW)
    return count <= LIMIT
