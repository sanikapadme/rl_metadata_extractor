import csv
import os
from datetime import datetime
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from app.models import MetadataRequest, FeedbackRequest
from app.extractor import extract_metadata
from app.rl_agent import update_reward, get_best_tags, reset_memory, load_memory

LOG_FILE = "app/logs/api_log.csv"

def log_event(event_type, text, tags=None, sentiment=None, reward=None):
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, mode="w", newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(["timestamp", "event_type", "text", "tags", "sentiment", "reward"])

    with open(LOG_FILE, mode="a", newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().isoformat(),
            event_type,
            text,
            ",".join(tags) if tags else "",
            sentiment or "",
            reward if reward is not None else ""
        ])

app = FastAPI()
templates = Jinja2Templates(directory="app/templates")

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/extract-metadata")
def extract_metadata_endpoint(request: MetadataRequest):
    prediction = extract_metadata(request.text, request.format)

    print(" Prediction:", prediction)  # Debug print

    #  Gracefully handle image loading or model issues
    if "error" in prediction:
        return JSONResponse(content=prediction, status_code=400)

    learned_tags = get_best_tags(request.text)
    if learned_tags:
        prediction["tags"] = learned_tags

    prediction["format"] = request.format or "text"
    log_event("extract", request.text, prediction["tags"], prediction["sentiment"])
    return prediction

@app.post("/feedback")
def feedback_endpoint(request: FeedbackRequest):
    update_reward(request.text, request.tags, request.reward)
    log_event("feedback", request.text, request.tags, reward=request.reward)
    return {"message": "Feedback recorded."}

@app.post("/reset-memory")
def reset_memory_endpoint():
    reset_memory()
    return {"message": "Memory reset."}

@app.get("/show-memory")
def show_memory():
    return load_memory()
