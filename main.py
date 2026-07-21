from fastapi import FastAPI, HTTPException
from rate_limiter.fixed_window import allow_request

app = FastAPI()

@app.get("/request")
def handle_request(client_id: str):
    if not allow_request(client_id):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    return {"status": "ok"}