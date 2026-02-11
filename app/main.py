from fastapi import FastAPI
from .database import engine
from .models import Base
from .routers import students, groups

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student Group Management API",
    description="API for managing students and groups (educational project)",
    version="1.0.0"
)

app.include_router(students.router)
app.include_router(groups.router)
