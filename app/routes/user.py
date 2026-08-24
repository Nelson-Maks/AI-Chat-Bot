from app.database.database import get_db
from app.utils.security import hash_password, verify_password
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException

from app.models.user import User
from app.dependencies import get_current_user
from app.schemas.user import UserResponse, UserUpdate, PasswordChange


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/me", response_model=UserResponse)
def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user

@router.patch("/me", response_model=UserResponse)
def update_me(
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if user_data.username is not None:
        current_user.username = user_data.username

    if user_data.email is not None:
        current_user.email = user_data.email

    db.commit()
    db.refresh(current_user)    

    return current_user

@router.patch("/me/password")
def change_password(
    password_data: PasswordChange,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    if not verify_password(
        password_data.current_password,
        current_user.password
    ):
        raise HTTPException(
            status_code=400,
            detail="Current password is incorrect"
        )
    current_user.password = hash_password(password_data.new_password)

    db.commit()

    return {"message": "Password changed successfully"}
