
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import User
from schemas import UserCreate, UserLogin, TokenResponse

from security import (
    hash_password,
    verify_password,
    create_access_token
)

router = APIRouter(tags=["Authentication"])


# ========================
# REGISTER
# ========================

@router.post(
    "/register",
    response_model=TokenResponse,
    status_code=201
)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):
    # Memeriksa email yang sudah terdaftar
    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=409,
            detail="Email sudah terdaftar"
        )

    # Hash password
    hashed_password = hash_password(user_data.password)

    # Membuat pengguna baru
    new_user = User(
        name=user_data.name,
        email=user_data.email,
        hashed_password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    # Membuat JWT
    access_token = create_access_token(
        data={"sub": str(new_user.id)}
    )

    return {"token": access_token}


# ========================
# LOGIN
# ========================

@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):
    # Mencari pengguna
    user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    # Memeriksa password
    if not user or not verify_password(
        user_data.password,
        user.hashed_password
    ):
        raise HTTPException(
            status_code=401,
            detail="Email atau password salah"
        )

    # Membuat JWT
    access_token = create_access_token(
        data={"sub": str(user.id)}
    )

    return {"token": access_token}
