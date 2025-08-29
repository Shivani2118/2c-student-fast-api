from fastapi import FastAPI
from routers import students, scores, departments
import models
import database

# Create tables on startup (PostgreSQL)
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Student REST API - Postgres Build")

app.include_router(students.router, prefix="/students", tags=["students"])
app.include_router(scores.router, prefix="/students", tags=["scores"])
app.include_router(departments.router,
                   prefix="/departments", tags=["departments"])


@app.get("/")
def root():
    return {"message": "Student REST API (Postgres). Visit /docs for OpenAPI UI."}
