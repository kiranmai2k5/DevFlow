from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from app.models.project import Project
from app.models.project_member import ProjectMember
from app.models.user import User
from app.models.task import Task
from app.schemas.project import ProjectCreate, ProjectUpdate


class ProjectService:

    # -----------------------------------------
    # HELPER: CHECK PROJECT MANAGEMENT ACCESS
    # -----------------------------------------

    @staticmethod
    def check_project_manager_access(
        project: Project,
        current_user: User
    ):
        if current_user.role == "admin":
            return

        if (
            current_user.role == "manager"
            and project.owner_id == current_user.id
        ):
            return

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You do not have permission to manage this project"
        )

    # -----------------------------------------
    # HELPER: CHECK PROJECT VISIBILITY
    # -----------------------------------------

    @staticmethod
    def check_project_access(
        db: Session,
        project: Project,
        current_user: User
    ):
        if current_user.role == "admin":
            return

        if project.owner_id == current_user.id:
            return

        membership = db.query(ProjectMember).filter(
            ProjectMember.project_id == project.id,
            ProjectMember.user_id == current_user.id
        ).first()

        if not membership:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You do not have access to this project"
            )

    # -----------------------------------------
    # CREATE PROJECT
    # -----------------------------------------

    @staticmethod
    def create_project(
        db: Session,
        project_data: ProjectCreate,
        current_user: User
    ):
        new_project = Project(
            name=project_data.name,
            description=project_data.description,
            start_date=project_data.start_date,
            end_date=project_data.end_date,
            status=project_data.status,
            priority=project_data.priority,
            owner_id=current_user.id
        )

        db.add(new_project)
        db.commit()
        db.refresh(new_project)

        return new_project

    # -----------------------------------------
    # GET ALL PROJECTS
    # -----------------------------------------

    @staticmethod
    def get_all_projects(
        db: Session,
        current_user: User
    ):
        query = db.query(Project).filter(
            Project.is_active.is_(True)
        )

        if current_user.role == "admin":
            return query.order_by(
                Project.created_at.desc()
            ).all()

        if current_user.role == "manager":
            return query.filter(
                Project.owner_id == current_user.id
            ).order_by(
                Project.created_at.desc()
            ).all()

        return query.join(
            ProjectMember,
            Project.id == ProjectMember.project_id
        ).filter(
            ProjectMember.user_id == current_user.id
        ).order_by(
            Project.created_at.desc()
        ).all()

    # -----------------------------------------
    # GET PROJECT BY ID
    # -----------------------------------------

    @staticmethod
    def get_project_by_id(
        db: Session,
        project_id: int,
        current_user: User
    ):
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.is_active.is_(True)
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        ProjectService.check_project_access(
            db, project, current_user
        )

        return project

    # -----------------------------------------
    # UPDATE PROJECT
    # -----------------------------------------

    @staticmethod
    def update_project(
        db: Session,
        project_id: int,
        project_data: ProjectUpdate,
        current_user: User
    ):
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.is_active.is_(True)
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        ProjectService.check_project_manager_access(
            project, current_user
        )

        update_data = project_data.model_dump(
            exclude_unset=True
        )

        new_start_date = update_data.get(
            "start_date", project.start_date
        )

        new_end_date = update_data.get(
            "end_date", project.end_date
        )

        if (
            new_start_date is not None
            and new_end_date is not None
            and new_end_date < new_start_date
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="End date cannot be earlier than start date"
            )

        for field, value in update_data.items():
            setattr(project, field, value)

        db.commit()
        db.refresh(project)

        return project

    # -----------------------------------------
    # ARCHIVE PROJECT
    # -----------------------------------------

    @staticmethod
    def archive_project(
        db: Session,
        project_id: int,
        current_user: User
    ):
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.is_active.is_(True)
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        ProjectService.check_project_manager_access(
            project, current_user
        )

        project.is_active = False

        db.commit()

        return {
            "message": "Project archived successfully"
        }

    # -----------------------------------------
    # ADD EMPLOYEE TO PROJECT
    # -----------------------------------------

    @staticmethod
    def add_project_member(
        db: Session,
        project_id: int,
        user_id: int,
        current_user: User
    ):
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.is_active.is_(True)
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        ProjectService.check_project_manager_access(
            project, current_user
        )

        employee = db.query(User).filter(
            User.id == user_id,
            User.is_active.is_(True)
        ).first()

        if not employee:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Active employee not found"
            )

        if employee.role != "employee":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Only employees can be assigned to projects"
            )

        existing_member = db.query(ProjectMember).filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        ).first()

        if existing_member:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Employee is already assigned to this project"
            )

        new_member = ProjectMember(
            project_id=project_id,
            user_id=user_id
        )

        db.add(new_member)
        db.commit()
        db.refresh(new_member)

        return new_member

    # -----------------------------------------
    # GET PROJECT MEMBERS
    # -----------------------------------------

    @staticmethod
    def get_project_members(
        db: Session,
        project_id: int,
        current_user: User
    ):
        project = ProjectService.get_project_by_id(
            db, project_id, current_user
        )

        return db.query(ProjectMember).filter(
            ProjectMember.project_id == project.id
        ).all()

    # -----------------------------------------
    # REMOVE EMPLOYEE FROM PROJECT
    # -----------------------------------------

    @staticmethod
    def remove_project_member(
        db: Session,
        project_id: int,
        user_id: int,
        current_user: User
    ):
        project = db.query(Project).filter(
            Project.id == project_id,
            Project.is_active.is_(True)
        ).first()

        if not project:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Project not found"
            )

        ProjectService.check_project_manager_access(
            project, current_user
        )

        membership = db.query(ProjectMember).filter(
            ProjectMember.project_id == project_id,
            ProjectMember.user_id == user_id
        ).first()

        if not membership:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Employee is not assigned to this project"
            )

        # Prevent removal when active tasks are assigned
        active_tasks = db.query(Task).filter(
            Task.project_id == project_id,
            Task.assigned_to == user_id,
            Task.is_active.is_(True)
        ).count()

        if active_tasks > 0:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=(
                    "Cannot remove employee because they have "
                    "active tasks assigned in this project. "
                    "Reassign or unassign their tasks first."
                )
            )

        db.delete(membership)
        db.commit()

        return {
            "message": "Employee removed from project successfully"
        }