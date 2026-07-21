import time
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

LIMIT = 5          # max requests
WINDOW = 10         # seconds

def allow_request(client_id: str) -> bool:
    key = f"rate:{client_id}:{int(time.time()) // WINDOW}"
    count = r.incr(key)
    if count == 1:
        r.expire(key, WINDOW)
    return count <= LIMIT