import os
from fastapi import FastAPI

app = FastAPI()
SERVER_ID = os.environ.get("SERVER_ID", "unknown")

@app.get("/")
def handle():
    return {"server_id": SERVER_ID, "message": "Hello from backend"}
