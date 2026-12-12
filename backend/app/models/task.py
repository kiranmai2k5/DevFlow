from datetime import date, datetime

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    func
)

from sqlalchemy.orm import (
    Mapped,
    mapped_column,
    relationship
)

from app.database.base import Base


class Task(Base):

    __tablename__ = "tasks"

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Task title
    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Task description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Associated project
    project_id: Mapped[int] = mapped_column(
        ForeignKey("projects.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Assigned employee
    assigned_to: Mapped[int | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
        index=True
    )

    # Task creator
    created_by: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Task status
    status: Mapped[str] = mapped_column(
        String(20),
        default="todo",
        nullable=False
    )

    # Task priority
    priority: Mapped[str] = mapped_column(
        String(20),
        default="medium",
        nullable=False
    )

    # Task starting date
    start_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Task deadline
    due_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    # Creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    # Modification timestamp
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False
    )

    # Soft deletion
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
    )

    # Relationship with Project
    project = relationship(
        "Project",
        back_populates="tasks"
    )

    # Relationship with assigned employee
    assignee = relationship(
        "User",
        back_populates="assigned_tasks",
        foreign_keys=[assigned_to]
    )

    # Relationship with task creator
    creator = relationship(
        "User",
        back_populates="created_tasks",
        foreign_keys=[created_by]
    )