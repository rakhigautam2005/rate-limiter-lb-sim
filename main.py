from fastapi import FastAPI, HTTPException
from rate_limiter.fixed_window import allow_request
from rate_limiter.sliding_window_log import allow_request as sliding_log_allow
from rate_limiter.sliding_window_counter import allow_request as sliding_counter_allow
from rate_limiter.token_bucket import allow_request as token_bucket_allow

app = FastAPI()

@app.get("/request")
def handle_request(client_id: str):
    if not allow_request(client_id):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    return {"status": "ok"}

@app.get("/request-sliding-log")
def handle_sliding_log(client_id: str):
    if not sliding_log_allow(client_id):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    return {"status": "ok"}

@app.get("/request-sliding-counter")
def handle_sliding_counter(client_id: str):
    if not sliding_counter_allow(client_id):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")
    return {"status": "ok"}

@app.get("/request-token-bucket")
async def handle_token_bucket(client_id: str):
    allowed = await token_bucket_allow(client_id)
    if not allowed:
        raise HTTPException(status_code=429, detail="Rate limit exceeded, waited too long")
    return {"status": "ok"}