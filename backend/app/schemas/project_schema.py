from pydantic import BaseModel , Field, field_validator

class ProjectCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    description: str = Field(..., min_length=10, max_length=500)

    @field_validator("name", "description")
    @classmethod
    def validate_field(cls, value):
        value = value.strip() 

        if not value:
            raise ValueError("Project can not be empty")
        
        return value


class ProjectUpdate(ProjectCreate):
    pass

class ProjectPatch(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=100)
    description: str | None = Field(default=None, min_length=10, max_length=500)

    @field_validator("name", "description")
    @classmethod
    def validate_strings(cls, value: str | None):
        if value is None:
            return value
        
        value = value.strip()
        if not value:
            raise ValueError("Field can not be empty")
        return value 

class ProjectResponse(BaseModel):
    id: int 
    name: str 
    description: str 


class ProjectSummary(BaseModel):
    id : int 
    name : str 
