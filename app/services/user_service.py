from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import User
from app.schemas.user import UserCreate
from app.core.security import hash_password
from sqlalchemy.exc import IntegrityError

def create_user(db: Session, request: UserCreate) -> User:

    existing_user = db.scalar(
        select(User).where(User.email==request.email)
        
    )
    if existing_user is not None:
     raise ValueError("Email already registered")

    existing_username = db.scalar(
        select(User).where(User.username==request.username)
    )
    if existing_username is not None:
        raise ValueError("Username already taken")

    password = hash_password(request.password)

    new_user = User(
        username = request.username,
        email = request.email,
        hashed_password = password
    )
    try:
        db.add(new_user)
        db.commit()
    except IntegrityError as e:
        db.rollback()
        raise ValueError("Username or email already registered") from e

    db.refresh(new_user)

    return new_user