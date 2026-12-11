# Module 3 – Project Management & Employee Assignment

## Objective
Implement project management functionality that allows administrators and managers to create and manage software projects and assign employees to projects.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Pydantic

## Database Tables

### 1. Projects
Stores project information:
- Project ID
- Name
- Description
- Start Date
- End Date
- Status
- Priority
- Owner ID
- Active Status
- Created At
- Updated At

### 2. Project Members
Manages employee-project assignments:
- Assignment ID
- Project ID
- User ID
- Assigned At

A unique constraint prevents duplicate employee assignments to the same project.

## Implemented Features

1. Create projects.
2. Retrieve all accessible projects.
3. Retrieve project details using project ID.
4. Update project information.
5. Archive projects using soft deletion.
6. Assign employees to projects.
7. View project members.
8. Remove employees from projects.

## Role-Based Access Control

- Admin: Can manage all projects.
- Manager: Can create projects and manage projects they own.
- Employee: Can view projects assigned to them.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /projects/ | Create project |
| GET | /projects/ | Retrieve accessible projects |
| GET | /projects/{project_id} | Retrieve project details |
| PUT | /projects/{project_id} | Update project |
| DELETE | /projects/{project_id} | Archive project |
| POST | /projects/{project_id}/members | Assign employee |
| GET | /projects/{project_id}/members | View project members |
| DELETE | /projects/{project_id}/members/{user_id} | Remove employee |

## Testing
All eight API endpoints were manually verified using FastAPI Swagger UI.

## Outcome
Successfully implemented project management and employee assignment functionality with database relationships, input validation, and role-based access control.