from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class User(Base):

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    full_name: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True,
        nullable=False
    )

    hashed_password: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )

    role: Mapped[str] = mapped_column(
        String(20),
        default="employee",
        nullable=False
    )

    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Projects owned by this user
    owned_projects = relationship(
        "Project",
        back_populates="owner",
        foreign_keys="Project.owner_id"
    )

    # Project assignments belonging to this user
    project_memberships = relationship(
        "ProjectMember",
        back_populates="user"
    )

    assigned_tasks = relationship(
    "Task",
    back_populates="assignee",
    foreign_keys="Task.assigned_to"
)

    created_tasks = relationship(
    "Task",
    back_populates="creator",
    foreign_keys="Task.created_by"
)
    # Tasks assigned to this user
    assigned_tasks = relationship(
    "Task",
    back_populates="assignee",
    foreign_keys="Task.assigned_to"
)

    # Tasks created by this user
    created_tasks = relationship(
    "Task",
    back_populates="creator",
    foreign_keys="Task.created_by"
)