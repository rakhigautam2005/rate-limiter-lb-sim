from rate_limiter.sliding_window_log import allow_request as sliding_log_allow
from fastapi import FastAPI, HTTPException
from rate_limiter.fixed_window import allow_request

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