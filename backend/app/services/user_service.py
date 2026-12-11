from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


class UserService:

    # Create a new user
    @staticmethod
    def create_user(
        db: Session,
        user_data: UserCreate
    ) -> User:

        existing_user = (
            db.query(User)
            .filter(User.email == user_data.email)
            .first()
        )

        if existing_user:
            raise ValueError("Email already registered.")

        new_user = User(
            full_name=user_data.full_name,
            email=user_data.email,
            hashed_password=hash_password(user_data.password)
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    # Get user by email
    @staticmethod
    def get_user_by_email(
        db: Session,
        email: str
    ) -> User | None:

        return (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

    # Authenticate user during login
    @staticmethod
    def authenticate_user(
        db: Session,
        email: str,
        password: str
    ) -> User | None:

        user = UserService.get_user_by_email(
            db,
            email
        )

        if not user:
            return None

        if not verify_password(
            password,
            user.hashed_password
        ):
            return None

        # Prevent inactive users from logging in
        if not user.is_active:
            return None

        return user

    # Get all users
    @staticmethod
    def get_all_users(
        db: Session
    ) -> list[User]:

        return db.query(User).all()

    # Get user by ID
    @staticmethod
    def get_user_by_id(
        db: Session,
        user_id: int
    ) -> User | None:

        return (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

    # Update user's profile
    @staticmethod
    def update_user(
        db: Session,
        user: User,
        user_data: UserUpdate
    ) -> User:

        if user_data.email is not None:

            existing_user = (
                db.query(User)
                .filter(User.email == user_data.email)
                .first()
            )

            if existing_user and existing_user.id != user.id:
                raise ValueError("Email already registered.")

            user.email = user_data.email

        if user_data.full_name is not None:
            user.full_name = user_data.full_name

        db.commit()
        db.refresh(user)

        return user

    # Change user's password
    @staticmethod
    def change_password(
        db: Session,
        user: User,
        current_password: str,
        new_password: str
    ) -> User:

        # Verify the current password
        if not verify_password(
            current_password,
            user.hashed_password
        ):
            raise ValueError("Current password is incorrect.")

        # Prevent using the same password again
        if current_password == new_password:
            raise ValueError(
                "New password must be different from the current password."
            )

        # Hash the new password before saving
        user.hashed_password = hash_password(new_password)

        # Save the updated password
        db.commit()
        db.refresh(user)

        return user

    # Deactivate a user (Admin only)
    @staticmethod
    def deactivate_user(
        db: Session,
        user_id: int
    ) -> User | None:

        user = (
            db.query(User)
            .filter(User.id == user_id)
            .first()
        )

        if not user:
            return None

        user.is_active = False

        db.commit()
        db.refresh(user)

        return user