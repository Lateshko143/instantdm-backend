from fastapi import FastAPI, Request, HTTPException, Query
from supabase import create_client, Client
import os
import httpx

app = FastAPI()

# Environment Variables
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
VERIFY_TOKEN = os.getenv("VERIFY_TOKEN", "instantdm_secret_123")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY) if SUPABASE_URL and SUPABASE_KEY else None

@app.get("/")
def home():
    return {"status": "InstantDM Backend Live & Running!"}

# Meta Webhook Verification Endpoint
@app.get("/webhook")
def verify_webhook(
    hub_mode: str = Query(None, alias="hub.mode"),
    hub_challenge: str = Query(None, alias="hub.challenge"),
    hub_verify_token: str = Query(None, alias="hub.verify_token")
):
    if hub_mode == "subscribe" and hub_verify_token == VERIFY_TOKEN:
        return int(hub_challenge)
    raise HTTPException(status_code=403, detail="Verification failed")

# Meta Webhook Incoming Event Endpoint
@app.post("/webhook")
async def handle_webhook(request: Request):
    data = await request.json()
    return {"status": "EVENT_RECEIVED", "data": data}
  
