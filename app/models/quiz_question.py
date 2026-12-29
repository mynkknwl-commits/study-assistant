from sqlalchemy import Integer, String, Text, JSON, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column,relationship
from app.db.base import Base


class QuizQuestion(Base):
    __tablename__ = "quiz_questions"
     
    id:Mapped[int]=mapped_column(
        Integer,
        primary_key=True
    )
    quiz_id:Mapped[str]=mapped_column(
        String(36),
        ForeignKey("quizzes.id"),
        nullable=False
    )
    question:Mapped[str]=mapped_column(
        Text,
        nullable=False
    )
    options:Mapped[list[str]]=mapped_column(
        JSON,
        nullable=False
    )
    correct_answer:Mapped[str]=mapped_column(
        Text,
        nullable=False
    )
    explanation:Mapped[str]=mapped_column(
        Text,
        nullable=False
    )
    position:Mapped[int]=mapped_column(
        Integer,
        nullable=False
    )
    quiz:Mapped["Quiz"] = relationship(
        back_populates="questions"
    )
   