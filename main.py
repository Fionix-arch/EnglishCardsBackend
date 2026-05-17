from contextlib import asynccontextmanager
from fastapi import FastAPI
from pydantic import BaseModel
from db.database import init_db
from routers.users import router as users_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield 
    
app = FastAPI(lifespan=lifespan)

app.include_router(users_router)
