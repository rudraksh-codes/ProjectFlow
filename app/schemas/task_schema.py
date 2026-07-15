from pydantic import BaseModel, Field
from enum import Enum

class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"

class TaskCreate(BaseModel):
    title : str = Field(..., min_length=3, max_length=100)
    description : str = Field(..., min_length=5)
    status : TaskStatus = TaskStatus.TODO
    project_id : int = Field(..., ge=1)

class TaskUpdate(BaseModel):
    title : str = Field(..., min_length=3, max_length=100)
    description : str = Field(..., min_length=5)
    status : TaskStatus 
    project_id : int = Field(..., ge=1)

class TaskPatch(BaseModel):
    title : str | None = Field(default=None, min_length=3, max_length=100)
    description : str | None = Field(default=None, min_length=5)
    status : TaskStatus | None = None
    project_id : int | None = Field(default=None, ge=1)

class TaskResponse(BaseModel):
    id : int 
    title : str
    description : str 
    status : TaskStatus 
    project_id : int