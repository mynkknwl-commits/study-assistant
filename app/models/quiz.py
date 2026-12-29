from sqlalchemy import String, Integer,DateTime,func 
from sqlalchemy.orm import Mapped, mapped_column,relationship
from app.db.base import Base
from datetime import datetime
from uuid import uuid4
from sqlalchemy import ForeignKey
class Quiz(Base):
    __tablename__ = "quizzes"

    id:Mapped[str]=mapped_column(
        String(36),
        primary_key=True,
        default=lambda:str(uuid4())
    
    )
    user_id:Mapped[int]=mapped_column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )
    topic:Mapped[str]=mapped_column(
        String(255),
        nullable=False
    )
    created_at:Mapped[datetime]=mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )
    user:Mapped["User"]=relationship(
        back_populates="quizzes"
    )
    questions: Mapped[list["QuizQuestion"]] = relationship(
        back_populates="quiz",
        cascade="all, delete-orphan",
        order_by="QuizQuestion.position"
    )
    