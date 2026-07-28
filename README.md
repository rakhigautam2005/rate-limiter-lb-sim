# Rate Limiter + Load Balancer Simulator

Distributed rate limiter and load balancer simulator in Python, implementing rate limiting algorithms, consistent hashing, and load balancing from scratch.

## What it does

- Four rate limiting algorithms: fixed window, sliding window log, sliding window counter, token bucket (queue-based, async)
- Consistent hash ring with virtual nodes for even load distribution
- Round-robin and consistent-hash based load balancing across multiple backend servers
- Live node add/remove without restarting the system
- Per-backend rate limiting enforced at the load balancer level

## Key results

- Load testing showed all three window-based rate limiters correctly reject requests beyond their limit within 2-3 seconds, while token bucket queues excess requests and processes them over time (took 17 seconds to accept all 20 requests instead of rejecting 15 of them).
- Consistent hashing was proven to redistribute only ~28% of keys when removing 1 of 3 backend servers, versus a naive hashing approach which would reshuffle nearly all keys.
- Verified live: removing a backend node from the running system correctly re-routes affected clients to a different backend without any code changes or restarts.

## Tech stack

Python, FastAPI, Redis, asyncio, httpx, Docker

## Architecture

Client -> Load Balancer (consistent hashing + rate limiting) -> Backend Servers (3x)

Each backend request is rate-limited independently using a token bucket keyed by backend + client ID.

## How to run it

docker compose up --build

This starts Redis, three backend servers, and the load balancer. The load balancer is exposed at http://localhost:8001.

Test it:
curl "http://localhost:8001/lb?client_id=alice"

Remove a node live:
curl -X POST "http://localhost:8001/lb/remove-node?node_name=server2"

Add it back:
curl -X POST "http://localhost:8001/lb/add-node?node_name=server2"

## Note

load_test.py was used for benchmarking the rate limiters before containerization (against localhost ports 9001-9003). The core algorithm logic is unchanged; only the Redis and backend hostnames changed for Docker networking.

```
Client
  |
  v
Load Balancer (consistent hashing + per-backend rate limiting)
  |
  +--> Backend Server 1
  +--> Backend Server 2
  +--> Backend Server 3
  |
  v
Redis (shared state: rate limit counters + hash ring)
```
