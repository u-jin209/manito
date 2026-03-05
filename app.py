from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from ai.gift import gift_ai
from ai.mission import mission_ai

app = FastAPI()

templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

@app.get("/ai/recommend")
def recommend(budget: int, relation: str):
    return {
        "gift": gift_ai(budget, relation),
        "mission": mission_ai(relation)
    }
