# main.py

from fastapi import FastAPI, Request
from pydantic import BaseModel
import json
import logging

# Set up logging for Render logs
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# --- OPTIONAL: Define the expected data structure ---
# This example is for a generic webhook with a 'message' and 'data' field.
# You MUST change this BaseModel to match the exact JSON structure of the external website's webhook payload.
class WebhookPayload(BaseModel):
    event_type: str = "default"
    data: dict = {}

app = FastAPI()

# --- Endpoint to receive the webhook ---
# The path must match the URL you give to the external website (e.g., https://your-app.onrender.com/webhook)
@app.post("/webhook")
async def handle_webhook(
    request: Request,
    payload: WebhookPayload # Use the Pydantic model for automatic validation
):
    # Log the incoming request details
    logger.info(f"Received Webhook from: {request.client.host}")
    logger.info(f"Event Type: {payload.event_type}")
    
    # --- YOUR LOGIC GOES HERE ---
    # Process the data (e.g., send a message to a different API, update a database, etc.)
    
    # Example processing:
    if payload.event_type == "new_update":
        # Do something with payload.data
        logger.info(f"Processing new_update data: {payload.data.get('user_id')}")
    else:
        logger.warning(f"Unhandled event type: {payload.event_type}")

    # The external website expects a quick 200 OK response to confirm receipt.
    return {"status": "success", "message": "Webhook received and processed."}

# --- Health Check Endpoint (Render uses this) ---
@app.get("/")
def read_root():
    return {"message": "Service is running and ready for webhooks at /webhook"}