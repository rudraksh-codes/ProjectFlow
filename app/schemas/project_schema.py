from pydantic import BaseModel , Field
from typing import Optional

class ProjectCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=5)

class ProjectUpdate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=5)

class ProjectPatch(BaseModel):
    name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, min_length=5)

class ProjectResponse(BaseModel):
    id: int 
    name: str 
    description: str 