from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

from app.routes import client, login, register
from app.auth_middleware import AuthenticateToken

templates = Jinja2Templates(directory="templates")
app = FastAPI(
    title="Technolog solutions API",
    description="API for techlog Solutions services CRM",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory="static"), name="static")
app.add_middleware(AuthenticateToken)

app.include_router(client.router)
app.include_router(client.front_router)
app.include_router(login.router)
app.include_router(register.router)

@app.get("/health")
def check_health():
    return {"status": "ok"}

@app.get("/", response_class=HTMLResponse)
async def front_page(request: Request):
   return templates.TemplateResponse("index.html", {"request": request, "titulo": "Techlog", "versao": "1.0.0"})

@app.get("/logout")
async def logout():
    response = RedirectResponse(url="/login", status_code=303)
    response.delete_cookies("session_token")
    return response



