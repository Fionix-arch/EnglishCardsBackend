from contextlib import asynccontextmanager
from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger
from pydantic import BaseModel
from sqlalchemy.exc import SQLAlchemyError
from db.database import init_db
from routers.users import router as users_router
from routers.catalogs import router as catalogs_router
from routers.cards import router as cards_router

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield 
    
app = FastAPI(lifespan=lifespan)

origins = [
    "http://localhost:5173"
]

@app.exception_handler(SQLAlchemyError)
async def db_exception(request: Request, ex: SQLAlchemyError):
    logger.error(f"error: {ex}")
    logger.info(f"info: {request.body}")

    return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                "database error": str(ex)
                }
            )
app.add_middleware(
        CORSMiddleware,
        allow_origins=origins,
        allow_credentials=True,
        allow_headers=["*"],
        allow_methods=["*"]
        )

app.include_router(users_router)
app.include_router(catalogs_router)
app.include_router(cards_router)
