from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.dependencies import (
    get_current_active_user,
    require_roles
)

from app.database.session import get_db
from app.models.user import User

from app.schemas.user import (
    PasswordChange,
    UserResponse,
    UserUpdate
)

from app.services.user_service import UserService


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# Get the currently logged-in user's profile
@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(
    current_user: User = Depends(get_current_active_user)
):
    return current_user


# Update the currently logged-in user's profile
@router.put(
    "/me",
    response_model=UserResponse
)
def update_my_profile(
    user_data: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    try:
        updated_user = UserService.update_user(
            db,
            current_user,
            user_data
        )

        return updated_user

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


# Change the currently logged-in user's password
@router.put(
    "/me/password"
)
def change_my_password(
    password_data: PasswordChange,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    try:
        UserService.change_password(
            db=db,
            user=current_user,
            current_password=password_data.current_password,
            new_password=password_data.new_password
        )

        return {
            "message": "Password changed successfully."
        }

    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


# Get all users (Admin only)
@router.get(
    "/",
    response_model=list[UserResponse],
    dependencies=[Depends(require_roles("admin"))]
)
def get_all_users(
    db: Session = Depends(get_db)
):
    return UserService.get_all_users(db)


# Get a user by ID (Admin only)
@router.get(
    "/{user_id}",
    response_model=UserResponse,
    dependencies=[Depends(require_roles("admin"))]
)
def get_user_by_id(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = UserService.get_user_by_id(
        db,
        user_id
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user


# Deactivate a user (Admin only)
@router.delete(
    "/{user_id}",
    response_model=UserResponse,
    dependencies=[Depends(require_roles("admin"))]
)
def deactivate_user(
    user_id: int,
    db: Session = Depends(get_db)
):
    user = UserService.deactivate_user(
        db,
        user_id
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return user