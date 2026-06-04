from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from app.models.client import Client, ClientCreateUpdate
from app.database.client_repository import ClientRepository
from app.dependencies import get_client_repository
from fastapi.requests import Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter(
    prefix="/api/clients"
)

front_router = APIRouter(
    prefix="/clients"
)

templates = Jinja2Templates(directory="templates")

@router.get("/", response_model=list[Client])
async def list_clients(client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    return await client_repository.list_clients()

@router.get("/{client_id}", response_model=Client | None)
async def get_client(client_repository: Annotated[ClientRepository, Depends(get_client_repository)], client_id: int) -> Client | None:
    client = await client_repository.get_client(client_id)

    if not client:
        raise HTTPException(status_code=404, detail="Client não encontrado")
    
    return client

@router.post("/", response_model=Client, status_code=201)
async def create_client(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
    client: ClientCreateUpdate
):
    return await client_repository.create_client(client)

@router.put("/{client_id}", response_model=Client | None)
async def update_client(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
    client_id: int,
    client: ClientCreateUpdate
):
    updated_client = await client_repository.update_client(client_id, client)
    if not updated_client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return update_client

@router.delete("/{client_id}", status_code=204)
async def delete_client(
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)],
    client_id: int
):
    success = await client_repository.delete_client(client_id)
    if not success:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
@front_router.get("/", response_class=HTMLResponse)
async def list_clients_page(request: Request, client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    clients = await client_repository.list_clients()
    return templates.TemplateResponse("Client.html", {"request": request, "clientes": clients, "titulo": "Lista de Clientes"})

@front_router.get("/novo", response_class=HTMLResponse)
async def create_client_page(request: Request):
    return await templates.TemplateResponse("clientes-form.html", {"request": request})

@front_router.get("/{client_id}", response_class=HTMLResponse)
async def update_client_page(
    request: Request,
    client_id: int,
    client_repository: Annotated[ClientRepository, Depends(get_client_repository)]
):
    client = await client_repository.get_client(client_id)

    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    
    return templates.TemplateResponse("clientes-form.html", {"request": request, "cliente": client})