from fastapi import FastAPI

from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.projects import router as projects_router
from app.api.tasks import router as tasks_router

app = FastAPI(
    title="DevFlow API",
    description="Enterprise Project Management Platform",
    version="1.0.0",
)

# Register API Routers
app.include_router(auth_router)
app.include_router(users_router)
app.include_router(projects_router)
app.include_router(tasks_router)
@app.get("/")
def home() -> dict[str, str]:
    return {"message": "Welcome to DevFlow API 🚀"}


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "Running Successfully"}