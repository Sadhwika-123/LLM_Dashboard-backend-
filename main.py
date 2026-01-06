from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

# Serve frontend static files
app.mount("/static", StaticFiles(directory="../frontend/static"), name="static")

# Serve templates
templates = Jinja2Templates(directory="../frontend/templates")

class PromptRequest(BaseModel):
    prompt: str

# Serve homepage
@app.get("/")
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

# API endpoint
@app.post("/compare")
async def compare(req: PromptRequest):
    return {
        "OpenAI": "Sample OpenAI response",
        "Claude": "Sample Claude response",
        "Gemini": "Sample Gemini response"
    }

  