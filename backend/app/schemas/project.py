from datetime import date, datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


# -----------------------------------------
# PROJECT CREATE SCHEMA
# -----------------------------------------

class ProjectCreate(BaseModel):
    name: str = Field(min_length=3, max_length=150)
    description: str | None = None

    start_date: date
    end_date: date

    status: Literal["planning", "active", "completed", "on_hold"] = "planning"
    priority: Literal["low", "medium", "high", "critical"] = "medium"

    @model_validator(mode="after")
    def validate_dates(self):
        if self.end_date < self.start_date:
            raise ValueError("End date cannot be earlier than start date")
        return self


# -----------------------------------------
# PROJECT UPDATE SCHEMA
# -----------------------------------------

class ProjectUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=150)
    description: str | None = None

    start_date: date | None = None
    end_date: date | None = None

    status: Literal["planning", "active", "completed", "on_hold"] | None = None
    priority: Literal["low", "medium", "high", "critical"] | None = None

    @model_validator(mode="after")
    def validate_dates(self):
        if (
            self.start_date is not None
            and self.end_date is not None
            and self.end_date < self.start_date
        ):
            raise ValueError("End date cannot be earlier than start date")

        return self


# -----------------------------------------
# PROJECT RESPONSE SCHEMA
# -----------------------------------------

class ProjectResponse(BaseModel):
    id: int
    name: str
    description: str | None

    start_date: date
    end_date: date

    status: str
    priority: str

    owner_id: int
    is_active: bool

    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


# -----------------------------------------
# PROJECT MEMBER ASSIGNMENT SCHEMA
# -----------------------------------------

class ProjectMemberCreate(BaseModel):
    user_id: int = Field(gt=0)


# -----------------------------------------
# EMPLOYEE DETAILS IN PROJECT MEMBERS
# -----------------------------------------

class ProjectMemberUserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    role: str

    model_config = ConfigDict(from_attributes=True)


# -----------------------------------------
# PROJECT MEMBER RESPONSE SCHEMA
# -----------------------------------------

class ProjectMemberResponse(BaseModel):
    id: int
    project_id: int
    user_id: int
    assigned_at: datetime

    user: ProjectMemberUserResponse

    model_config = ConfigDict(from_attributes=True)