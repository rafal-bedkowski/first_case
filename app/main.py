import json
import random
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.db import get_client
from app.models import Case, EventIn, FeedbackIn

APP_DIR = Path(__file__).parent
DATA_DIR = APP_DIR.parent / "data"

app = FastAPI(title="First Case — Product Sense Practice Tool")

app.mount("/static", StaticFiles(directory=APP_DIR / "static"), name="static")
templates = Jinja2Templates(directory=APP_DIR / "templates")

# Framework template is static content, loaded once at startup.
with open(DATA_DIR / "framework_template.json") as f:
    FRAMEWORK = json.load(f)


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    return templates.TemplateResponse(
        "index.html", {"request": request, "framework": FRAMEWORK}
    )


@app.get("/api/case/random", response_model=Case)
def get_random_case(category: str | None = None):
    client = get_client()
    query = client.table("cases").select("*")
    if category:
        query = query.eq("category", category)
    result = query.execute()
    rows = result.data
    if not rows:
        raise HTTPException(status_code=404, detail="No cases found for this category")
    return random.choice(rows)


@app.post("/api/event")
def log_event(event: EventIn):
    client = get_client()
    client.table("events").insert(event.model_dump(exclude_none=True)).execute()
    return {"status": "ok"}


@app.post("/api/feedback")
def submit_feedback(feedback: FeedbackIn):
    client = get_client()
    client.table("feedback").insert(feedback.model_dump(exclude_none=True)).execute()
    return {"status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}
