from fastapi import Depends
from typing import Annotated

from app.database.local import DatabaseLocal
from app.database.client_repository import ClientRepository
from app.database.user_repository import UserRepository

db = DatabaseLocal()

def get_db() -> DatabaseLocal:
    return db

def get_client_repository(db: Annotated[DatabaseLocal, Depends(get_db)]) -> ClientRepository:
    return ClientRepository(db)

def get_user_repository(db: Annotated[DatabaseLocal, Depends(get_db)]) -> UserRepository:
    return UserRepository(db)