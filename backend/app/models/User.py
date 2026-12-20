
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.db import Base
from sqlalchemy import (
    Index, text,
)

from datetime import date

class User(Base):
    """ User model in DB"""
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(autoincrement='auto', primary_key=True, nullable=False, unique=True)
    email: Mapped[str] = mapped_column(nullable=False, unique=True)
    username: Mapped[str] = mapped_column(nullable=False, unique=True)
    password: Mapped[str] = mapped_column(nullable=False)
    joined_at: Mapped[date] = mapped_column(server_default=text('NOW()'),nullable=False)
    avatar_filename: Mapped[str] = mapped_column(default="default.png", nullable=False) # '*.png' ==> Image transparency and lower resolution
    created_urls: Mapped[list["Url"]] = relationship(back_populates="owner") # List of URL's Python-Object

    __table_args__ = (
        Index("user_idx", "id"),
    )
