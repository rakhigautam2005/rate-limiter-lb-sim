import time
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)

LIMIT = 5
WINDOW = 10

def allow_request(client_id):
    now = time.time()
    current_window = int(now // WINDOW)
    previous_window = current_window - 1

    current_key = f"sw_count:{client_id}:{current_window}"
    previous_key = f"sw_count:{client_id}:{previous_window}"

    current_count = int(r.get(current_key) or 0)
    previous_count = int(r.get(previous_key) or 0)

    elapsed_in_current = (now % WINDOW) / WINDOW
    weighted_count = previous_count * (1 - elapsed_in_current) + current_count

    if weighted_count < LIMIT:
        pipe = r.pipeline()
        pipe.incr(current_key)
        pipe.expire(current_key, WINDOW * 2)
        pipe.execute()
        return True
    return False
