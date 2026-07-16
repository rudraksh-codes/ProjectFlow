from pydantic import BaseModel, Field
from enum import Enum
from datetime import date

class TaskStatus(str, Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    DONE = "done"

class TaskCreate(BaseModel):
    title : str = Field(..., min_length=3, max_length=100)
    description : str = Field(..., min_length=10, max_length=500)
    priority: int = Field(
        ...,
        ge=1,
        le=5
    )
    due_date: date
    status : TaskStatus = TaskStatus.TODO
    project_id : int = Field(..., ge=1)
    assignee_id: int = Field(..., ge=1)

class TaskUpdate(TaskCreate):
    status : TaskStatus 



class TaskPatch(BaseModel):
    title : str | None = Field(None, min_length=3, max_length=100)
    description : str | None = Field(None, min_length=10, max_length=500)
    priority: int = Field(
        None,
        ge=1,
        le=5
    )
    due_date: date | None = None
    status : TaskStatus | None = None
    project_id : int = Field(..., ge=1)
    assignee_id: int = Field(..., ge=1)

class TaskResponse(BaseModel):
    id : int 
    title : str
    description : str 
    priority: int
    due_date: date
    status : TaskStatus 
    project_id : int
    assignee_id: int