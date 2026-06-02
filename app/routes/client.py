from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from app.models.client import Client, ClientCreateUpdate
from app.database.client_repository import ClientRepository
from app.dependencies import get_client_repository

router = APIRouter(
    prefix="/clients"
)
client_list = [
    Client(id_=1, name="rodrigo", email="rod@email.com", phone="43998086369"),
    Client(id_=2, name="rodrigo", email="rod@email.com", phone="43998086369")
]

@router.get("/", response_model=list[Client])
async def list_clients(client_repository: Annotated[ClientRepository, Depends(get_client_repository)]):
    return await client_repository.list_client()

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