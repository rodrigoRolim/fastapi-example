from pydantic import BaseModel

class User(BaseModel):
    id_: int
    name: str
    email: str
    password: str

class UserCreateUpdate(BaseModel):
    name: str
    email: str
    password: str