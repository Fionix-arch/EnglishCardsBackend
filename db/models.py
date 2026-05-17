from __future__ import annotations
from datetime import datetime
from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)

class Users(Base):
    __tablename__="users"

    name: Mapped[str] = mapped_column()
    email: Mapped[str] = mapped_column(unique=True)
    password: Mapped[str] = mapped_column()
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    catalogs: Mapped[list[Catalogs]] = relationship(back_populates="user")



class Catalogs(Base):
    __tablename__="catalogs"

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column()

    user: Mapped[Users] = relationship(back_populates="catalogs")
    cards: Mapped[list[Cards]] = relationship(back_populates="catalog")

class Cards(Base):
    __tablename__="cards"

    catalog_id: Mapped[int] = mapped_column(ForeignKey("catalogs.id", ondelete="CASCADE"))
    picture: Mapped[str | None] = mapped_column()
    source_text: Mapped[str] = mapped_column()
    target_text: Mapped[str] = mapped_column()
    description: Mapped[str] = mapped_column()
    sound: Mapped[str | None] = mapped_column()

    catalog: Mapped[Catalogs] = relationship(back_populates="cards") 
