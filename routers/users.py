from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])

@router.get("/users")
async def get_users(users_ids: list[int]):

