# DevFlow – Completed Modules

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

- **Admin:** Can manage all projects.
- **Manager:** Can create projects and manage projects they own.
- **Employee:** Can view projects assigned to them.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/projects/` | Create project |
| GET | `/projects/` | Retrieve accessible projects |
| GET | `/projects/{project_id}` | Retrieve project details |
| PUT | `/projects/{project_id}` | Update project |
| DELETE | `/projects/{project_id}` | Archive project |
| POST | `/projects/{project_id}/members` | Assign employee |
| GET | `/projects/{project_id}/members` | View project members |
| DELETE | `/projects/{project_id}/members/{user_id}` | Remove employee |

## Testing
All eight API endpoints were manually verified using FastAPI Swagger UI.

## Outcome
Successfully implemented project management and employee assignment functionality with database relationships, input validation, and role-based access control.

---

# Module 4 – Task Management

## Objective
Implement task management functionality that allows administrators and project managers to create, assign, track, update, and manage tasks within software projects.

## Technologies Used
- Python
- FastAPI
- PostgreSQL
- SQLAlchemy ORM
- Alembic
- Pydantic
- JWT Authentication
- Role-Based Access Control (RBAC)

## Database Table

### 1. Tasks
Stores task information:
- Task ID
- Title
- Description
- Project ID
- Assigned User ID
- Created By User ID
- Status
- Priority
- Start Date
- Due Date
- Created At
- Updated At
- Active Status

### Database Relationships
- One project can contain multiple tasks.
- One user can be assigned multiple tasks.
- One user can create multiple tasks.
- Each task belongs to one project.
- Each task has a creator.
- A task can optionally have an assigned employee.

### Foreign Key Constraints
- `project_id` references `projects.id`.
- `assigned_to` references `users.id` and allows NULL values.
- `created_by` references `users.id`.

Soft deletion is implemented using the `is_active` field.

## Task Status Values
- `todo`
- `in_progress`
- `in_review`
- `blocked`
- `completed`
- `cancelled`

## Task Priority Values
- `low`
- `medium`
- `high`
- `critical`

## Implemented Features

1. Create tasks within projects.
2. Assign tasks to project members.
3. Retrieve tasks belonging to a project.
4. Retrieve individual task details using task ID.
5. Retrieve tasks assigned to the logged-in user.
6. Retrieve tasks assigned to a specific user.
7. Update task information.
8. Update task status.
9. Assign or unassign employees from tasks.
10. Soft-delete tasks.
11. Prevent removal of project members who still have active assigned tasks.
12. Validate task dates and project membership.
13. Implement database transaction rollback handling.

## Role-Based Access Control

- **Admin:** Can access and manage tasks across projects.
- **Manager:** Can manage tasks in projects they own and assign tasks to active project members.
- **Employee:** Can view their assigned tasks and update the status of their own assigned tasks.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/tasks/` | Create a task |
| GET | `/tasks/my-tasks` | Retrieve logged-in user's tasks |
| GET | `/projects/{project_id}/tasks` | Retrieve tasks belonging to a project |
| GET | `/users/{user_id}/tasks` | Retrieve tasks assigned to a user |
| GET | `/tasks/{task_id}` | Retrieve task details |
| PUT | `/tasks/{task_id}` | Update task information |
| PATCH | `/tasks/{task_id}/status` | Update task status |
| PATCH | `/tasks/{task_id}/assignment` | Assign or unassign a task |
| DELETE | `/tasks/{task_id}` | Soft-delete a task |

## Database Migration
- Migration Revision: `d2e2ab461397`
- Previous Revision: `440f0b4e2040`
- Migration managed using Alembic.

## Verification
The following implementation checks were completed:
- Python compilation checks for relevant modules.
- SQLAlchemy relationship configuration verification.
- Alembic migration revision verification.
- Backend startup verification.
- FastAPI Swagger documentation accessibility verification.

## Outcome
Successfully implemented task management functionality with project-based task organization, employee assignment, task status tracking, input validation, database relationships, soft deletion, and role-based authorization.