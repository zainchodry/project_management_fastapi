from fastapi import FastAPI
from app.database import Base, engine

from app.routes.auth_routes import router as auth_router
from app.routes.user_routes import router as user_router
from app.routes.project_routes import router as project_router
from app.routes.task_routes import router as task_router
from app.routes.comment_routes import router as comment_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Professional PMS")

app.include_router(auth_router, prefix="/api/v1")
app.include_router(user_router, prefix="/api/v1")
app.include_router(project_router, prefix="/api/v1")
app.include_router(task_router, prefix="/api/v1")
app.include_router(comment_router, prefix="/api/v1")