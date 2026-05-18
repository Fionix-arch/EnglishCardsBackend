from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_404_NOT_FOUND
from utils.schemas import GetCatalogs, RespCatalogs, CreateCatalog, DeleteCatalog
from db.models import Catalogs
from db.database import get_session

router = APIRouter(prefix="/catalogs", tags=["Catalogs"])

@router.get("/", response_model=list[RespCatalogs])
async def get_catalogs(get_catalogs: GetCatalogs = Depends(), db: AsyncSession = Depends(get_session)):
    query = select(Catalogs).where(Catalogs.user_id == get_catalogs.user_id) 
    result = await db.execute(query)
    catalogs = result.scalars().all()

    return catalogs

@router.post("/add-catalog")
async def add_catalog(catalog: CreateCatalog, db: AsyncSession = Depends(get_session)):
    new_catalog = Catalogs(
            user_id=catalog.user_id,
            name=catalog.name
            )
    
    db.add(new_catalog)
    await db.commit()

    return {"status": "acces"}

@router.post("/delete-catalog")
async def delete_catalog(catalog: DeleteCatalog, db: AsyncSession = Depends(get_session)):
    query = select(Catalogs).where(Catalogs.id == catalog.id)    
    result = await db.execute(query)
    target_catalog = result.scalar_one_or_none()

    if not target_catalog:
        raise HTTPException(
                status_code=HTTP_404_NOT_FOUND
                )

    await db.delete(target_catalog)
    await db.commit()

    return {"status": "access"}
