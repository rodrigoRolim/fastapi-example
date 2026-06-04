from typing import Annotated
from fastapi import APIRouter, Form, Depends
from app.database.user_repository import UserRepository
from app.dependencies import get_user_repository, get_db
from fastapi.requests import Request
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from app.models.user import UserCreateUpdate


router = APIRouter(
    prefix="/registro"
)

templates = Jinja2Templates(directory="templates")

@router.get("/", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse("registro.html", {"request": request})

@router.post("/")
async def register_user(
    user_repository: Annotated[UserRepository, Depends(get_user_repository)],
    request: Request,
    name = Form(...),
    email = Form(...),
    password = Form(...),
    confirm_password = Form(...)
):
    data = {
        "name": name,
        "email": email,
        "password": password,
        "confirm_password": confirm_password
    }

    if not all([email, password, name, confirm_password]):
        return templates.TemplateResponse("registro.html", {
            "request": request,
            "error": "Campos obrigatórios faltantes",
            **data
        })
    
    exists_user = await user_repository.get_user_by_email(email)
    if exists_user:
        return templates.TemplateResponse("register.html", {
            "request": request,
            "error": "Usuário inválido",
            **data
        }) 
    user_create = UserCreateUpdate(name, email, password)
    user = await user_repository.create_user(**user_create)
    if user:
        response = RedirectResponse(url="/login", status_code=303)
        return response
    
    return templates.TemplateResponse("registro.html", {
        "request": request,
        "error": "Não foi possível criar um usuário",
        **data
    })
    
