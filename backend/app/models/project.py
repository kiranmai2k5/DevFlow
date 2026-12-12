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


class Project(Base):

    __tablename__ = "projects"

    # Primary key
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    # Project name
    name: Mapped[str] = mapped_column(
        String(150),
        nullable=False
    )

    # Project description
    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    # Project starting date
    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    # Project deadline
    end_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    # Project status
    status: Mapped[str] = mapped_column(
        String(20),
        default="planning",
        nullable=False
    )

    # Project priority
    priority: Mapped[str] = mapped_column(
        String(20),
        default="medium",
        nullable=False
    )

    # Project owner / manager
    owner_id: Mapped[int] = mapped_column(
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False,
        index=True
    )

    # Soft deletion
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False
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

    # Relationship with User (project owner)
    owner = relationship(
        "User",
        back_populates="owned_projects",
        foreign_keys=[owner_id]
    )

    # Relationship with ProjectMember
    members = relationship(
        "ProjectMember",
        back_populates="project",
        cascade="all, delete-orphan"
    )
    tasks = relationship(
        "Task",
        back_populates="project"
)
    # Relationship with Tasks
    tasks = relationship(
    "Task",
    back_populates="project"
    )
