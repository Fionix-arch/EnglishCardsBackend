from pydantic import BaseModel

class GetUser(BaseModel):
    id: int

class LoginUser(BaseModel):
    email: str
    password: str

class RespUser(BaseModel):
    id: int
    name: str

class CreateUser(BaseModel):
    name: str
    email: str
    password: str

class GetCatalogs(BaseModel):
    user_id: int

class RespCatalogs(BaseModel):
    id: int
    name: str

class CreateCatalog(BaseModel):
    user_id: int
    name: str

class DeleteCatalog(BaseModel):
    id: int

class GetCards(BaseModel):
    catalog_id: int

class RespCards(BaseModel):
    id: int
    source_text: str
    target_text: str
    description: str | None = None

class ChangeCard(BaseModel):
    id: int
    source_text: str | None = None
    target_text: str | None = None
    description: str | None = None
    catalog_id: int | None = None

class CreateCard(BaseModel):
    source_text: str
    target_text: str
    description: str | None = None
    catalog_id: int

class DeleteCard(BaseModel):
    id: int

