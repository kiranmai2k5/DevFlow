from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.core.dependencies import get_current_active_user
from app.models.user import User

from app.schemas.task import (
    TaskCreate,
    TaskUpdate,
    TaskStatusUpdate,
    TaskAssignmentUpdate,
    TaskResponse
)

from app.services.task_service import TaskService


router = APIRouter(
    tags=["Task Management"]
)


# -----------------------------------------
# CREATE TASK
# -----------------------------------------

@router.post(
    "/tasks/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.create_task(
        db, task_data, current_user
    )


# -----------------------------------------
# GET MY TASKS
# -----------------------------------------

@router.get(
    "/tasks/my-tasks",
    response_model=list[TaskResponse]
)
def get_my_tasks(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.get_my_tasks(
        db, current_user
    )


# -----------------------------------------
# GET TASKS BY PROJECT
# -----------------------------------------

@router.get(
    "/projects/{project_id}/tasks",
    response_model=list[TaskResponse]
)
def get_project_tasks(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.get_project_tasks(
        db, project_id, current_user
    )


# -----------------------------------------
# GET TASKS ASSIGNED TO USER
# -----------------------------------------

@router.get(
    "/users/{user_id}/tasks",
    response_model=list[TaskResponse]
)
def get_user_tasks(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.get_user_tasks(
        db, user_id, current_user
    )


# -----------------------------------------
# GET TASK BY ID
# -----------------------------------------

@router.get(
    "/tasks/{task_id}",
    response_model=TaskResponse
)
def get_task_by_id(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.get_task_by_id(
        db, task_id, current_user
    )


# -----------------------------------------
# UPDATE TASK
# -----------------------------------------

@router.put(
    "/tasks/{task_id}",
    response_model=TaskResponse
)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.update_task(
        db, task_id, task_data, current_user
    )


# -----------------------------------------
# UPDATE TASK STATUS
# -----------------------------------------

@router.patch(
    "/tasks/{task_id}/status",
    response_model=TaskResponse
)
def update_task_status(
    task_id: int,
    status_data: TaskStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.update_task_status(
        db,
        task_id,
        status_data.status,
        current_user
    )


# -----------------------------------------
# ASSIGN OR UNASSIGN TASK
# -----------------------------------------

@router.patch(
    "/tasks/{task_id}/assignment",
    response_model=TaskResponse
)
def update_task_assignment(
    task_id: int,
    assignment_data: TaskAssignmentUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.update_task_assignment(
        db,
        task_id,
        assignment_data.assigned_to,
        current_user
    )


# -----------------------------------------
# DELETE TASK (SOFT DELETE)
# -----------------------------------------

@router.delete(
    "/tasks/{task_id}"
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    return TaskService.delete_task(
        db, task_id, current_user
    )