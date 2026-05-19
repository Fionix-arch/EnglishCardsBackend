from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_401_UNAUTHORIZED, HTTP_404_NOT_FOUND
from utils.schemas import CreateUser, GetUser, LoginUser, RespUser
from db.models import Users
from db.database import get_session

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/login-user")
async def login_user(user: LoginUser, db: AsyncSession = Depends(get_session)):
    query = select(Users).where(Users.email == user.email)
    result = await db.execute(query)
    db_user = result.scalar_one_or_none()

    if not db_user:
        raise HTTPException(
                status_code=HTTP_404_NOT_FOUND
                )
    if db_user.password != user.password: 
        raise HTTPException(
                status_code=HTTP_401_UNAUTHORIZED
                )
    
    return {"status": "succes", "user_id": db_user.id, "name": db_user.name}


@router.post("/add-user")
async def add_user(user: CreateUser, db: AsyncSession = Depends(get_session)):
    new_user = Users(
            name=user.name,
            email=user.email,
            password=user.password
            )
    db.add(new_user)
    await db.flush()
    await db.commit()

    return {"status": "succes", "user_id": new_user.id}
