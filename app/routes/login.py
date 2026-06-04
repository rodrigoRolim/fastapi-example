from typing import Annotated
from fastapi import APIRouter, Form, Depends
from app.database.user_repository import UserRepository
from app.dependencies import get_user_repository, get_db
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(
    prefix="/login"
)

templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/")
async def login(
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
    request: Request, email = Form(...), password = Form(...),
):
    user = await user_repository.get_user_by_email_password(email=email, passoword=password)
    if user:
        response = RedirectResponse(url="/", status_code=303)
        response.set_cookie(key="session_token", value="token-senha", httponly=True)
    
        return response

    return templates.TemplateResponse("login.html",  {
        "request": request,
        "email": email,
        "password": password,
        "error": "Credenciais inválidas",
    })
    
@router.post("/")
async def login(request: Request, email=Form(...), senha=Form(...)):
    if email == "admin@technolog.com.br" and senha == "senha123":
        response = RedirectResponse(ulr="/", status_code=303)
        response.set_cookie(key="session_token", value="token-senha", httponly=True)
        return response

    return templates.TemplateResponse("login.html", {
        "request": request,
        "email": email,
        "senha": senha,
        "error": "Credenciais inválidas"
    })

