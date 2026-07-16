from pydantic import BaseModel, Field, field_validator
from enum import Enum
from datetime import date
from app.schemas.user_schema import UserSummary
from app.schemas.project_schema import ProjectSummary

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

    @field_validator("due_date")
    @classmethod
    def validate_due_date(cls, value: date):
        if value < date.today():
            raise ValueError("Due date can not be in past")
        
        return value

    @field_validator("title", "description")
    @classmethod
    def validate_string_fields(cls, value: str):
        value = value.strip()
        if not value:
            raise ValueError("field can't be empty")
        return value


class TaskUpdate(TaskCreate):
    status : TaskStatus 



class TaskPatch(BaseModel):
    title : str | None = Field(None, min_length=3, max_length=100)
    description : str | None = Field(None, min_length=10, max_length=500)
    priority: int | None = Field(
        None,
        ge=1,
        le=5
    )
    due_date: date | None = None
    status : TaskStatus | None = None
    project_id : int | None = Field(default=None, ge=1)
    assignee_id: int  | None = Field(default=None, ge=1)

    @field_validator("due_date")
    @classmethod
    def validate_due_date(cls, value: date | None):
        
        if value is None:
            return None

        if value < date.today():
            raise ValueError("Due date can not be in past")
        
        return value
    

    @field_validator("title", "description")
    @classmethod
    def validate_string_fields(cls, value: str | None):
        if value is None:
            return None

        value = value.strip()
        if not value:
            raise ValueError("field can't be empty")
        
        return value
    

class TaskResponse(BaseModel):
    id : int 
    title : str
    description : str 
    priority: int
    due_date: date
    status : TaskStatus 
    project : ProjectSummary
    assignee : UserSummary