import httpx
from fastapi import FastAPI
from consistent_hash import ConsistentHashRing

app = FastAPI()

BACKEND_MAP = {
    "server1": "http://localhost:9001",
    "server2": "http://localhost:9002",
    "server3": "http://localhost:9003",
}

ring = ConsistentHashRing(nodes=list(BACKEND_MAP.keys()))

@app.get("/lb")
async def load_balance(client_id: str):
    server_name = ring.get_node(client_id)
    backend_url = BACKEND_MAP[server_name]
    async with httpx.AsyncClient() as client:
        response = await client.get(backend_url)
    result = response.json()
    result["routed_via"] = server_name
    return result
