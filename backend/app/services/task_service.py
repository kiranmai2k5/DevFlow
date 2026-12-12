from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.task import Task
from app.models.project import Project
from app.models.project_member import ProjectMember
from app.models.user import User

from app.schemas.task import (
    TaskCreate,
    TaskUpdate
)

from app.services.project_service import ProjectService


class TaskService:

    # -----------------------------------------
    # HELPER: GET ACTIVE TASK
    # -----------------------------------------

    @staticmethod
    def get_active_task(db: Session, task_id: int):

        task = db.query(Task).filter(
            Task.id == task_id,
            Task.is_active.is_(True)
        ).first()

        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )

        return task

    # -----------------------------------------
    # HELPER: CHECK TASK ACCESS
    # -----------------------------------------

    @staticmethod
    def check_task_access(
        db: Session,
        task: Task,
        current_user: User
    ):

        if current_user.role == "admin":
            return

        if current_user.role == "manager":
            if task.project.owner_id == current_user.id:
                return

        if (
            current_user.role == "employee"
            and task.assigned_to == current_user.id
        ):
            return

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to access this task"
        )

    # -----------------------------------------
    # HELPER: CHECK EMPLOYEE PROJECT MEMBERSHIP
    # -----------------------------------------

    @staticmethod
    def check_project_membership(
        db: Session,
        project_id: int,
        user_id: int
    ):

        employee = db.query(User).filter(
            User.id == user_id,
            User.is_active.is_(True),
            User.role == "employee"
        ).first()

        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Active employee not found"
            )

        membership = db.query(ProjectMember).filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        ).first()

        if not membership:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Employee is not a member of this project"
            )

        return employee

    # -----------------------------------------
    # CREATE TASK
    # -----------------------------------------

    @staticmethod
    def create_task(
        db: Session,
        task_data: TaskCreate,
        current_user: User
    ):

        project = db.query(Project).filter(
            Project.id == task_data.project_id,
            Project.is_active.is_(True)
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        ProjectService.check_project_manager_access(
            project,
            current_user
        )

        if task_data.assigned_to is not None:
            TaskService.check_project_membership(
                db,
                project.id,
                task_data.assigned_to
            )

        try:
            new_task = Task(
                title=task_data.title,
                description=task_data.description,
                project_id=project.id,
                assigned_to=task_data.assigned_to,
                created_by=current_user.id,
                status=task_data.status,
                priority=task_data.priority,
                start_date=task_data.start_date,
                due_date=task_data.due_date
            )

            db.add(new_task)
            db.commit()
            db.refresh(new_task)

            return new_task

        except Exception:
            db.rollback()
            raise

    # -----------------------------------------
    # GET TASKS BY PROJECT
    # -----------------------------------------

    @staticmethod
    def get_project_tasks(
        db: Session,
        project_id: int,
        current_user: User
    ):

        project = ProjectService.get_project_by_id(
            db,
            project_id,
            current_user
        )

        if (
            current_user.role == "manager"
            and project.owner_id != current_user.id
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can view tasks only in projects you own"
            )

        query = db.query(Task).filter(
            Task.project_id == project.id,
            Task.is_active.is_(True)
        )

        if current_user.role == "employee":
            query = query.filter(
                Task.assigned_to == current_user.id
            )

        return query.order_by(
            Task.created_at.desc()
        ).all()

    # -----------------------------------------
    # GET TASK BY ID
    # -----------------------------------------

    @staticmethod
    def get_task_by_id(
        db: Session,
        task_id: int,
        current_user: User
    ):

        task = TaskService.get_active_task(
            db,
            task_id
        )

        TaskService.check_task_access(
            db,
            task,
            current_user
        )

        return task

    # -----------------------------------------
    # GET MY TASKS
    # -----------------------------------------

    @staticmethod
    def get_my_tasks(
        db: Session,
        current_user: User
    ):

        query = db.query(Task).filter(
            Task.is_active.is_(True)
        )

        if current_user.role != "admin":
            query = query.filter(
                Task.assigned_to == current_user.id
            )

        return query.order_by(
            Task.created_at.desc()
        ).all()

    # -----------------------------------------
    # GET TASKS ASSIGNED TO A USER
    # -----------------------------------------

    @staticmethod
    def get_user_tasks(
        db: Session,
        user_id: int,
        current_user: User
    ):

        if (
            current_user.role != "admin"
            and current_user.id != user_id
        ):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You cannot view another user's tasks"
            )

        user = db.query(User).filter(
            User.id == user_id,
            User.is_active.is_(True)
        ).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Active user not found"
            )

        return db.query(Task).filter(
            Task.assigned_to == user_id,
            Task.is_active.is_(True)
        ).order_by(
            Task.created_at.desc()
        ).all()

    # -----------------------------------------
    # UPDATE TASK
    # -----------------------------------------

    @staticmethod
    def update_task(
        db: Session,
        task_id: int,
        task_data: TaskUpdate,
        current_user: User
    ):

        task = TaskService.get_active_task(
            db,
            task_id
        )

        ProjectService.check_project_manager_access(
            task.project,
            current_user
        )

        update_data = task_data.model_dump(
            exclude_unset=True
        )

        new_start_date = update_data.get(
            "start_date",
            task.start_date
        )

        new_due_date = update_data.get(
            "due_date",
            task.due_date
        )

        if (
            new_start_date is not None
            and new_due_date is not None
            and new_due_date < new_start_date
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Due date cannot be earlier than start date"
            )

        try:
            for field, value in update_data.items():
                setattr(task, field, value)

            db.commit()
            db.refresh(task)

            return task

        except Exception:
            db.rollback()
            raise

    # -----------------------------------------
    # UPDATE TASK STATUS
    # -----------------------------------------

    @staticmethod
    def update_task_status(
        db: Session,
        task_id: int,
        new_status: str,
        current_user: User
    ):

        task = TaskService.get_active_task(
            db,
            task_id
        )

        if current_user.role == "employee":

            if task.assigned_to != current_user.id:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="You can update only your assigned tasks"
                )

        else:

            ProjectService.check_project_manager_access(
                task.project,
                current_user
            )

        try:
            task.status = new_status

            db.commit()
            db.refresh(task)

            return task

        except Exception:
            db.rollback()
            raise

    # -----------------------------------------
    # ASSIGN OR UNASSIGN TASK
    # -----------------------------------------

    @staticmethod
    def update_task_assignment(
        db: Session,
        task_id: int,
        assigned_to: int | None,
        current_user: User
    ):

        task = TaskService.get_active_task(
            db,
            task_id
        )

        ProjectService.check_project_manager_access(
            task.project,
            current_user
        )

        if assigned_to is not None:
            TaskService.check_project_membership(
                db,
                task.project_id,
                assigned_to
            )

        try:
            task.assigned_to = assigned_to

            db.commit()
            db.refresh(task)

            return task

        except Exception:
            db.rollback()
            raise

    # -----------------------------------------
    # DELETE TASK (SOFT DELETE)
    # -----------------------------------------

    @staticmethod
    def delete_task(
        db: Session,
        task_id: int,
        current_user: User
    ):

        task = TaskService.get_active_task(
            db,
            task_id
        )

        ProjectService.check_project_manager_access(
            task.project,
            current_user
        )

        try:
            task.is_active = False

            db.commit()

            return {
                "message": "Task deleted successfully"
            }

        except Exception:
            db.rollback()
            raise