from app.database.base import Base
from app.database.session import engine

# Import all models
from app.models import User, Project, ProjectMember


def init_db():
    Base.metadata.create_all(bind=engine)

    print("Database tables created successfully!")


if __name__ == "__main__":
    init_db()