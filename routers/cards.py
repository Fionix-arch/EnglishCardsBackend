from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from utils.schemas import GetCards, RespCards, ChangeCard, CreateCard, DeleteCard
from db.models import Cards
from db.database import get_session

router = APIRouter(prefix="/cards", tags=["Cards"])

@router.get("/", response_model=list[RespCards])
async def get_cards(get_cards: GetCards = Depends(), db: AsyncSession = Depends(get_session)): 
    query = select(Cards).where(Cards.catalog_id == get_cards.catalog_id) 
    result = await db.execute(query)
    cards = result.scalars().all()

    return cards

@router.patch("/change-card")
async def change_card(card: ChangeCard, db: AsyncSession = Depends(get_session)):
    query = select(Cards).where(Cards.id == card.id)
    result = await db.execute(query)
    db_card = result.scalar_one_or_none()

    update_card = card.model_dump(exclude_unset=True, exclude={"id"})

    for key, var in update_card.items():
        setattr(db_card, key, var)

    await db.commit()

    return {"status": "succes"}

@router.post("/add-card")
async def add_card(card: CreateCard, db: AsyncSession = Depends(get_session)):
    new_card = Cards(
            source_text=card.source_text,
            target_text=card.target_text,
            description=card.description,
            catalog_id = card.catalog_id
            )
    db.add(new_card)
    await db.commit()

    return {"status": "succes"}

@router.post("/delete-card")
async def delete_card(card: DeleteCard, db: AsyncSession = Depends(get_session)):
    query = select(Cards).where(Cards.id == card.id)
    result = await db.execute(query)
    db_card = result.scalar_one_or_none()

    await db.delete(db_card)
    await db.commit()

    return {"status": "succes"}

