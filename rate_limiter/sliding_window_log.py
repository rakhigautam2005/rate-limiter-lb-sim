import time
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

LIMIT = 5
WINDOW = 10  # seconds

def allow_request(client_id: str) -> bool:
    key = f"sw_log:{client_id}"
    now = time.time()
    window_start = now - WINDOW

    # remove timestamps older than the window
    r.zremrangebyscore(key, 0, window_start)

    # count how many requests remain in the window
    count = r.zcard(key)

    if count < LIMIT:
        r.zadd(key, {str(now): now})
        r.expire(key, WINDOW)
        return True
    return False