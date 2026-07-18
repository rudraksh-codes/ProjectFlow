from fastapi import FastAPI
from app.routers.project_router import router as project_router 
from app.routers.task_router import router as task_router
from app.routers.attachment_router import router as attachment_router
from app.routers.auth_router import router as auth_router 
from app.routers.user_router import router as user_router 
from app.routers.comment_router import router as comment_router 

from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(docs_url=None)


app = FastAPI(
    title="ProjectFlow API's",
    version="2.0.0",
    description="ProjectFlow Project Management API"
)

app.include_router(project_router)
app.include_router(task_router)
app.include_router(user_router)
app.include_router(attachment_router)
app.include_router(auth_router)
app.include_router(comment_router)


@app.get("/")
def root():
    return {"message" : "application is running"}

