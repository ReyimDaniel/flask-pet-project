from sqlalchemy.orm import Session
from app.models import user as models
from app.schemas import user_schema as schemas


def create_user(db: Session, data: schemas.UserCreate):
    user = models.User(username=data.username, email=data.email)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()


def get_users(db: Session):
    return db.query(models.User).all()


def update_user(db: Session, user_id: int, data: schemas.UserUpdate):
    user = get_user(db, user_id)
    if not user:
        return None

    if data.username is not None:
        user.username = data.username
    if data.email is not None:
        user.email = data.email

    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int):
    user = get_user(db, user_id)
    if not user:
        return False

    db.delete(user)
    db.commit()
    return True
