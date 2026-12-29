from sqlalchemy import String, Integer, Boolean, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column,relationship
from app.db.base import Base
from datetime import datetime


class User(Base):
    __tablename__ = "users"
    id:Mapped[int]=mapped_column(
        Integer,
        primary_key=True
        )
    username:Mapped[str]=mapped_column(
        String(50),
        unique=True,
        nullable=False
        )
    email:Mapped[str]=mapped_column(
        String(255),
        unique=True,
        nullable=False
        )
    hashed_password:Mapped[str]=mapped_column(
        String(255),
        nullable=False
        )
    is_active:Mapped[bool]=mapped_column(
        Boolean,
        default=True,
        nullable=False
        )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
        )
    quizzes: Mapped[list["Quiz"]] = relationship(
    back_populates="user"
    )
    