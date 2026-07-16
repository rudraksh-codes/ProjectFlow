from fastapi import FastAPI
from app.routers.project_router import router as project_router 
from app.routers.task_router import router as task_router

app = FastAPI(
    title="ProjectFlow API's",
    version="2.0.0",
    description="ProjectFlow Project Management API"
)

app.include_router(project_router)
app.include_router(task_router)

@app.get("/")
def root():
    return {"message" : "application is running"}

