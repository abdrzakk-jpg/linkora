
from sqlalchemy.orm import mapped_column, Mapped, relationship
from app.db import Base
from sqlalchemy import (
    Index,
    ForeignKey,
    false
)


class Url(Base):
    """ URL model in DB"""
    
    __tablename__ = 'urls'
    
    id: Mapped[str] = mapped_column(primary_key=True, nullable=False, unique=True)
    long_url: Mapped[str] = mapped_column( primary_key=True, nullable=False, unique=True)
    valid: Mapped[bool] = mapped_column(default=false(), nullable=False) # True/False, depends on url reachability
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE", onupdate="CASCADE"), nullable=False) # owner_id fk
    owner: Mapped["User"] = relationship(back_populates="created_urls") # owner Python-Object (hold the Owner[User] data)
    
    __table_args__ = (
        Index("long_url_idx", "long_url"),
    )