from datetime import date, datetime
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    model_validator
)


TaskStatus = Literal[
    "todo",
    "in_progress",
    "in_review",
    "blocked",
    "completed",
    "cancelled"
]

TaskPriority = Literal[
    "low",
    "medium",
    "high",
    "critical"
]


class TaskBase(BaseModel):

    title: str = Field(
        min_length=1,
        max_length=150
    )

    description: str | None = None

    status: TaskStatus = "todo"

    priority: TaskPriority = "medium"

    start_date: date | None = None

    due_date: date | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if (
            self.start_date is not None
            and self.due_date is not None
            and self.due_date < self.start_date
        ):
            raise ValueError(
                "Due date cannot be earlier than start date"
            )

        return self


class TaskCreate(TaskBase):

    project_id: int

    assigned_to: int | None = None


class TaskUpdate(BaseModel):

    title: str | None = Field(
        default=None,
        min_length=1,
        max_length=150
    )

    description: str | None = None

    status: TaskStatus | None = None

    priority: TaskPriority | None = None

    start_date: date | None = None

    due_date: date | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if (
            self.start_date is not None
            and self.due_date is not None
            and self.due_date < self.start_date
        ):
            raise ValueError(
                "Due date cannot be earlier than start date"
            )

        return self


class TaskStatusUpdate(BaseModel):

    status: TaskStatus


class TaskAssignmentUpdate(BaseModel):

    assigned_to: int | None = None


class TaskResponse(TaskBase):

    model_config = ConfigDict(from_attributes=True)

    id: int

    project_id: int

    assigned_to: int | None

    created_by: int

    created_at: datetime

    updated_at: datetime

    is_active: bool