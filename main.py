from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

class Item(BaseModel):
    name: str

@app.post("/items/")
def create_item(item: Item):
    return {"item_name": item.name, "item_id": 42}
