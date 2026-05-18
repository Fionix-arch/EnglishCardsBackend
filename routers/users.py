from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from utils.schemas import CreateUser
from db.models import Users
from db.database import get_session

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/")
async def get_users(users_ids: list[int]):
    pass

@router.post("/add-user")
async def add_user(user: CreateUser, db: AsyncSession = Depends(get_session)):
    new_user = Users(
            name=user.name,
            email=user.email,
            password=user.password
            )
    db.add(new_user)
    await db.commit()

    return {"status": "succes"}
