import httpx
from fastapi import FastAPI, HTTPException
from consistent_hash import ConsistentHashRing
from rate_limiter.token_bucket import allow_request as token_bucket_allow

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

    allowed = await token_bucket_allow(f"{server_name}:{client_id}")
    if not allowed:
        raise HTTPException(status_code=429, detail=f"Rate limit exceeded for {server_name}")

    async with httpx.AsyncClient() as client:
        response = await client.get(backend_url)
    result = response.json()
    result["routed_via"] = server_name
    return result

@app.post("/lb/remove-node")
def remove_node(node_name: str):
    ring.remove_node(node_name)
    return {"message": f"{node_name} removed from ring"}

@app.post("/lb/add-node")
def add_node(node_name: str):
    ring.add_node(node_name)
    return {"message": f"{node_name} added to ring"}
