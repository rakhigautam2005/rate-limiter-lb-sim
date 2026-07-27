import itertools
import httpx
from fastapi import FastAPI

app = FastAPI()

BACKENDS = [
    "http://localhost:9001",
    "http://localhost:9002",
    "http://localhost:9003",
]

backend_cycle = itertools.cycle(BACKENDS)

@app.get("/lb")
async def load_balance():
    backend_url = next(backend_cycle)
    async with httpx.AsyncClient() as client:
        response = await client.get(backend_url)
    return response.json()
