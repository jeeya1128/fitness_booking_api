from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app import models, schemas
from app.auth import hash_password, verify_password
from app.token import create_access_token

router = APIRouter()


# ---------------- SIGNUP ----------------
@router.post("/signup")
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pw = hash_password(user.password)

    new_user = models.User(
        name=user.name,
        email=user.email,
        hashed_password=hashed_pw
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User created successfully"}


# ---------------- LOGIN ----------------
@router.post("/login")
def login(user: schemas.UserLogin, db: Session = Depends(get_db)):

    db_user = db.query(models.User).filter(
        models.User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(status_code=400, detail="Invalid credentials")

    if not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    token = create_access_token(
        data={"user_id": db_user.id, "email": db_user.email}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

from app.security import get_current_user


@router.get("/my-bookings")
def my_bookings(
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user)
):

    bookings = db.query(models.Booking).filter(
        models.Booking.user_id == user_id
    ).all()

    return {
        "total": len(bookings),
        "bookings": [
            {
                "id": b.id,
                "slot": b.slot,
                "status": b.status
            }
            for b in bookings
        ]
    }