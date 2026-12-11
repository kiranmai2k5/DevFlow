from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.core.dependencies import get_current_active_user, require_roles
from app.models.user import User

from app.schemas.project import (
    ProjectCreate,
    ProjectUpdate,
    ProjectResponse,
    ProjectMemberCreate,
    ProjectMemberResponse
)

from app.services.project_service import ProjectService


router = APIRouter(
    prefix="/projects",
    tags=["Project Management"]
)


# -----------------------------------------
# CREATE PROJECT
# -----------------------------------------

@router.post(
    "/",
    response_model=ProjectResponse,
    status_code=status.HTTP_201_CREATED
)
def create_project(
    project_data: ProjectCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        require_roles("admin", "manager")
    )
):
    return ProjectService.create_project(
        db, project_data, current_user
    )


# -----------------------------------------
# GET ALL PROJECTS
# -----------------------------------------

@router.get(
    "/",
    response_model=list[ProjectResponse]
)
def get_all_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return ProjectService.get_all_projects(
        db, current_user
    )


# -----------------------------------------
# GET PROJECT BY ID
# -----------------------------------------

@router.get(
    "/{project_id}",
    response_model=ProjectResponse
)
def get_project_by_id(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return ProjectService.get_project_by_id(
        db, project_id, current_user
    )


# -----------------------------------------
# UPDATE PROJECT
# -----------------------------------------

@router.put(
    "/{project_id}",
    response_model=ProjectResponse
)
def update_project(
    project_id: int,
    project_data: ProjectUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return ProjectService.update_project(
        db, project_id, project_data, current_user
    )


# -----------------------------------------
# ARCHIVE PROJECT
# -----------------------------------------

@router.delete(
    "/{project_id}"
)
def archive_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return ProjectService.archive_project(
        db, project_id, current_user
    )


# -----------------------------------------
# ADD EMPLOYEE TO PROJECT
# -----------------------------------------

@router.post(
    "/{project_id}/members",
    response_model=ProjectMemberResponse,
    status_code=status.HTTP_201_CREATED
)
def add_project_member(
    project_id: int,
    member_data: ProjectMemberCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return ProjectService.add_project_member(
        db,
        project_id,
        member_data.user_id,
        current_user
    )


# -----------------------------------------
# GET PROJECT MEMBERS
# -----------------------------------------

@router.get(
    "/{project_id}/members",
    response_model=list[ProjectMemberResponse]
)
def get_project_members(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return ProjectService.get_project_members(
        db, project_id, current_user
    )


# -----------------------------------------
# REMOVE EMPLOYEE FROM PROJECT
# -----------------------------------------

@router.delete(
    "/{project_id}/members/{user_id}"
)
def remove_project_member(
    project_id: int,
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return ProjectService.remove_project_member(
        db, project_id, user_id, current_user
    )